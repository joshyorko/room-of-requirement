#!/usr/bin/env bash
# Executed as vscode, retaining the Wolfi rootless/network/cgroup/bind contracts.
set -euo pipefail

command -v podman
command -v buildah
command -v skopeo
runtime_dir="/run/user/$(id -u)"
runtime_ready=0
for ((attempt=0; attempt<30; attempt++)); do
    if [[ -d "$runtime_dir" ]] && [[ "$(stat -c %a "$runtime_dir")" == 700 ]]; then
        runtime_ready=1
        break
    fi
    sleep 1
done
if [[ "$runtime_ready" != 1 ]]; then
    echo "Podman runtime directory was not ready after 30 attempts: $runtime_dir" >&2
    exit 1
fi
export XDG_RUNTIME_DIR="$runtime_dir"
case "${ROR_IMAGE_VARIANT:-wolfi}" in
    wolfi) expected_manager=cgroupfs ;;
    wolfi-systemd) expected_manager=systemd ;;
    *) echo "Unsupported Podman smoke variant: ${ROR_IMAGE_VARIANT}" >&2; exit 1 ;;
esac
podman_info="$(podman info --format '{{.Host.Security.Rootless}} {{.Store.GraphDriverName}} {{.Host.NetworkBackend}} {{.Host.CgroupManager}}')"
printf 'Podman runtime: %s; expected cgroup manager: %s\n' "$podman_info" "$expected_manager"
test "$podman_info" = "true overlay netavark ${expected_manager}"
podman run --rm docker.io/library/alpine:3.22 sh -c 'wget -q -O- https://example.com >/dev/null'
cpu_max="$(podman run --rm --cpus 0.25 docker.io/library/alpine:3.22 cat /sys/fs/cgroup/cpu.max)"
printf 'Podman cpu.max: %s\n' "$cpu_max"
read -r quota period <<< "$cpu_max"
if ! [[ "$quota" =~ ^[1-9][0-9]*$ && "$period" =~ ^[1-9][0-9]*$ ]] || (( quota * 4 != period )); then
    echo "Expected a quarter CPU inside the rootless container" >&2
    exit 1
fi
bind_dir="$(mktemp -d)"
trap 'rm -rf "$bind_dir"' EXIT
printf 'wolfi-podman\n' > "$bind_dir/marker"
test "$(podman run --rm -v "$bind_dir:/mnt:ro" docker.io/library/alpine:3.22 cat /mnt/marker)" = wolfi-podman
buildah info >/dev/null
skopeo inspect docker://docker.io/library/alpine:3.22 >/dev/null
