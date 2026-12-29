#!/usr/bin/env bash
set -euo pipefail

bundle="${ROR_CONTAINER_TOOLS_BUNDLE:-/usr/local/share/ror/container-tools}"
root="${ROR_CONTAINER_TOOLS_ROOT:-/}"
manifest="${bundle}/manifest.json"

if [[ "${root}" != /* ]]; then
    echo "Container tools destination root must be absolute" >&2
    exit 1
fi
root="${root%/}"

# Validate the entire bundle before replacing any installed tool. Only the
# documented tool destinations and locally built APK payloads are accepted.
wolfi=false
if [[ -f "${root}/etc/os-release" ]] && grep -Eq '^ID=("wolfi"|wolfi)$' "${root}/etc/os-release"; then
    wolfi=true
fi
work_dir="$(mktemp -d)"
trap 'rm -rf "${work_dir}"' EXIT
jq -ers --argjson wolfi "${wolfi}" '
def valid_manifest:
    type == "object" and
    (.go_version | type == "string" and length > 0) and
    (.x_net_version | type == "string" and length > 0) and
    (.artifacts | type == "array" and length > 0) and
    ([.artifacts[].path] | length == (unique | length)) and
    all(.artifacts[];
        type == "object" and
        (.sha256 | type == "string" and test("^[a-f0-9]{64}$")) and
        (.path | type == "string")
    ) and
    if $wolfi then
        all(.artifacts[]; has("destination") | not) and
        ([.artifacts[].path |
            (capture("^apk/(?<package>buildah|podman-6[.]0|skopeo)-[0-9]+[.][0-9]+[.][0-9]+-r1000[.]apk\\z").package // null)]
            | sort == ["buildah", "podman-6.0", "skopeo"])
    else
        ([.artifacts[] | {key: .path, value: .destination}] | from_entries) == {
            "bin/docker-compose": "/usr/local/bin/docker-compose",
            "bin/docker-buildx": "/usr/libexec/docker/cli-plugins/docker-buildx",
            "bin/containerd": "/usr/bin/containerd",
            "bin/ctr": "/usr/bin/ctr",
            "bin/containerd-shim-runc-v2": "/usr/bin/containerd-shim-runc-v2"
        }
    end;
if length != 1 then error("expected exactly one manifest") else .[0] end |
select(valid_manifest) |
.artifacts[] | [.path, .sha256, (.destination // "-")] | @tsv
' "${manifest}" > "${work_dir}/artifacts"

apks=()
while IFS=$'\t' read -r artifact expected destination; do
    if [[ ! -f "${bundle}/${artifact}" || -L "${bundle}/${artifact}" ]] || \
        [[ "$(realpath --relative-to="${bundle}" "${bundle}/${artifact}")" != "${artifact}" ]]; then
        echo "Missing or unsafe container tools artifact: ${artifact}" >&2
        exit 1
    fi
    checksum="$(sha256sum "${bundle}/${artifact}")"
    if [[ "${checksum%% *}" != "${expected}" ]]; then
        echo "Container tools checksum mismatch: ${artifact}" >&2
        exit 1
    fi
    if [[ "${wolfi}" == true ]]; then
        apks+=("${bundle}/${artifact}")
    fi
done < "${work_dir}/artifacts"

if [[ "${wolfi}" == true ]]; then
    apk_root=()
    if [[ -n "${root}" ]]; then
        apk_root=(--root "${root}")
    fi
    # Disable repositories and network access so relaxed signature checking
    # applies only to checksum-verified local files. Missing dependencies fail.
    apk "${apk_root[@]}" add --no-network --repositories-file /dev/null \
        --allow-untrusted --upgrade "${apks[@]}"
else
    while IFS=$'\t' read -r artifact expected destination; do
        install -D -m 0755 "${bundle}/${artifact}" "${root}${destination}"
    done < "${work_dir}/artifacts"

    for plugin_dir in \
        /usr/local/lib/docker/cli-plugins \
        /usr/local/libexec/docker/cli-plugins \
        /usr/lib/docker/cli-plugins \
        /usr/libexec/docker/cli-plugins; do
        install -d "${root}${plugin_dir}"
        ln -sfn "${root}/usr/local/bin/docker-compose" "${root}${plugin_dir}/docker-compose"
        if [[ "${plugin_dir}" != /usr/libexec/docker/cli-plugins ]]; then
            ln -sfn "${root}/usr/libexec/docker/cli-plugins/docker-buildx" \
                "${root}${plugin_dir}/docker-buildx"
        fi
    done
fi

install -D -m 0644 "${manifest}" "${root}/usr/share/ror/container-tools/manifest.json"
