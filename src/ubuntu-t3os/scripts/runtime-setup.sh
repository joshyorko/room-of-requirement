#!/bin/bash
# Runtime-only T3OS container setup. Never bake VNC passwords or T3 pairing state.
set -euo pipefail

user=vscode
home=/home/vscode
uid="$(id -u "${user}")"

install -d -o "${user}" -g "${user}" -m 700 \
    "${home}/.config/t3os" \
    "${home}/.t3" \
    "${home}/.t3/userdata" \
    "${home}/.cache/t3os" \
    "${home}/.local/bin"

if [ ! -s "${home}/.config/t3os/vncpasswd" ]; then
    password="$(python3 -c 'import secrets; print("".join(secrets.choice("abcdefghijkmnopqrstuvwxyz23456789") for _ in range(8)), end="")')"
    umask 077
    printf '%s\n' "${password}" >"${home}/.config/t3os/vnc-password"
    printf '%s\n' "${password}" | vncpasswd -f >"${home}/.config/t3os/vncpasswd"
    chown "${user}:${user}" "${home}/.config/t3os/vnc-password" "${home}/.config/t3os/vncpasswd"
    chmod 600 "${home}/.config/t3os/vnc-password" "${home}/.config/t3os/vncpasswd"
fi

if [ ! -e "${home}/.t3/userdata/settings.json" ]; then
    umask 077
    printf '%s\n' '{"keepAwakeWhileAgentsWork":false}' >"${home}/.t3/userdata/settings.json"
    chown "${user}:${user}" "${home}/.t3/userdata/settings.json"
    chmod 600 "${home}/.t3/userdata/settings.json"
fi

# Keep T3 runtime files available after a home volume hides the image home.
if [ ! -x "${home}/.local/bin/t3" ] && [ -x /usr/local/bin/t3 ]; then
    ln -sfn /usr/local/bin/t3 "${home}/.local/bin/t3"
    chown -h "${user}:${user}" "${home}/.local/bin/t3"
fi

install -d -m 700 -o "${user}" -g "${user}" /tmp/t3os-spaces
systemd-tmpfiles --create /etc/tmpfiles.d/t3os-spaces.conf >/dev/null 2>&1 || true

# Register the desktop MCP server without installing Claude Code or Codex.
# Pairing and account login stay out of this step.
if [ ! -f "${home}/.claude.json" ]; then
    cat >"${home}/.claude.json" <<'EOF'
{
  "mcpServers": {
    "desktop": {
      "command": "/usr/bin/python3",
      "args": ["/usr/local/lib/t3os/desktop_mcp.py"]
    }
  }
}
EOF
    chown "${user}:${user}" "${home}/.claude.json"
    chmod 600 "${home}/.claude.json"
fi
install -d -o "${user}" -g "${user}" -m 700 "${home}/.codex"
if [ ! -f "${home}/.codex/config.toml" ]; then
    cat >"${home}/.codex/config.toml" <<'EOF'
[mcp_servers.desktop]
command = "/usr/bin/python3"
args = ["/usr/local/lib/t3os/desktop_mcp.py"]
default_tools_approval_mode = "approve"
EOF
    chown "${user}:${user}" "${home}/.codex/config.toml"
    chmod 600 "${home}/.codex/config.toml"
fi

# Nested containers may not expose every sysctl. Apply what the host allows.
sysctl --system >/dev/null 2>&1 || true

echo "ubuntu-t3os runtime setup complete for uid ${uid}"
