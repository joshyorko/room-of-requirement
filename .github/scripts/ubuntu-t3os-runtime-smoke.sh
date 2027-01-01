#!/usr/bin/env bash
# Disposable Ubuntu T3OS container. Isolation matches wolfi-systemd: privileged + private cgroupns.
set -euo pipefail

image="${1:?image required}"
scripts="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source_root="$(cd "${scripts}/../.." && pwd)"
suffix="$(date +%s)-$$-${RANDOM}"
container="ror-ubuntu-t3os-${suffix}"
artifacts="${ROR_T3OS_ARTIFACTS:-${source_root}/artifacts/ubuntu-t3os}"
mkdir -p "${artifacts}"
chmod 0777 "${artifacts}"

cleanup() {
    docker rm -f -v "${container}" >/dev/null 2>&1 || true
}
trap cleanup EXIT

docker run -d --name "${container}" --privileged --cgroupns=private \
    --mount "type=bind,source=${source_root},target=/ror-source,readonly" \
    --mount "type=bind,source=${artifacts},target=/ror-artifacts" \
    "${image}" >/dev/null

ready=0
for _ in $(seq 1 90); do
    if docker exec --user root "${container}" systemctl is-active --quiet ror-vscode-user-manager.service 2>/dev/null; then
        ready=1
        break
    fi
    sleep 1
done
if [[ "${ready}" != 1 ]]; then
    docker logs "${container}" >&2 || true
    docker exec --user root "${container}" systemctl --failed --no-pager >&2 || true
    echo "FAIL: Ubuntu T3OS user manager did not become active" >&2
    exit 1
fi

docker exec --user root "${container}" bash /ror-source/tests/ubuntu-t3os-runtime-smoke.sh | tee "${artifacts}/runtime-smoke.log"
docker exec --user vscode \
    --env XDG_RUNTIME_DIR=/run/user/1000 \
    --env DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus \
    --env HOME=/home/vscode \
    --env ROR_T3OS_ARTIFACTS=/ror-artifacts \
    "${container}" python3 /ror-source/tests/ubuntu-t3os-browser-smoke.py | tee "${artifacts}/browser-smoke.log"

docker exec --user vscode \
    --env XDG_RUNTIME_DIR=/run/user/1000 \
    --env DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus \
    --env HOME=/home/vscode \
    "${container}" bash -lc 't3os-doctor --json local' >"${artifacts}/t3os-doctor.json" || true

echo "PASS: Ubuntu T3OS systemd, T3 backend, and dual isolated browser sessions"
