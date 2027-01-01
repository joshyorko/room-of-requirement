#!/usr/bin/env bash
set -euo pipefail

fail() {
    echo "FAIL: $*" >&2
    exit 1
}

[ "$(cat /proc/1/comm)" = systemd ] || fail "PID 1 is not systemd"
[[ "$(readlink /proc/1/exe)" == */systemd ]] || fail "/proc/1/exe is not systemd"
grep -q 'VERSION_ID="26.04"' /etc/os-release || fail "guest is not Ubuntu 26.04"

state="$(systemctl is-system-running 2>&1 || true)"
case "${state}" in
    running|degraded) ;;
    *)
        systemctl --failed --no-pager >&2 || true
        fail "system manager is ${state}; expected running or degraded"
        ;;
esac
echo "system state: ${state}"
systemctl --failed --no-pager || true

systemctl is-active --quiet ror-container-init.service || fail "RoR initialization unit is inactive"
systemctl is-active --quiet systemd-logind.service || fail "logind is inactive"
systemctl is-active --quiet user@1000.service || fail "vscode user manager is inactive"
loginctl show-user vscode --property=Linger --value | grep -qx yes || fail "vscode lingering is not enabled"
[ -S /run/user/1000/bus ] || fail "vscode user D-Bus socket is missing"

user_systemctl() {
    runuser -u vscode -- env XDG_RUNTIME_DIR=/run/user/1000 \
        DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus \
        systemctl --user "$@"
}

for unit in t3os-display.service t3os-wm.service t3os-panel.service t3os-spaced.service t3code.service; do
    ready=0
    for _ in $(seq 1 90); do
        if user_systemctl is-active --quiet "${unit}"; then
            ready=1
            break
        fi
        sleep 1
    done
    if [ "${ready}" != 1 ]; then
        user_systemctl status "${unit}" --no-pager >&2 || true
        fail "user service ${unit} is inactive"
    fi
done

[ -S /tmp/.X11-unix/X99 ] || fail "shared display :99 is missing"
socket_ready=0
for _ in $(seq 1 30); do
    if [ -S /tmp/t3os-spaces/ctl.sock ]; then
        socket_ready=1
        break
    fi
    sleep 1
done
[ "${socket_ready}" = 1 ] || fail "space daemon socket is missing"
[ -s /home/vscode/.config/t3os/vncpasswd ] || fail "runtime VNC password was not created"
[ ! -e /etc/t3os/tailscale-authkey ] || fail "image contains a Tailscale auth key"

# T3 backend readiness: upstream doctor uses this well-known endpoint.
ready=0
for _ in $(seq 1 60); do
    if [ -f /home/vscode/.t3/userdata/server-runtime.json ]; then
        port="$(python3 -c 'import json; print(json.load(open("/home/vscode/.t3/userdata/server-runtime.json"))["port"])')"
        if curl -q --noproxy '*' -fsS --max-time 4 "http://127.0.0.1:${port}/.well-known/t3/environment" | python3 -c 'import json,sys; data=json.load(sys.stdin); raise SystemExit(0 if data.get("environmentId") else 1)'; then
            echo "T3 environment ready on port ${port}"
            ready=1
            break
        fi
    fi
    sleep 1
done
[ "${ready}" = 1 ] || {
    user_systemctl status t3code.service --no-pager >&2 || true
    journalctl --user -u t3code.service -n 80 --no-pager >&2 || true
    fail "T3 backend did not report ready"
}

printf 'PASS: systemd PID 1, T3OS user services, and T3 backend readiness\n'
