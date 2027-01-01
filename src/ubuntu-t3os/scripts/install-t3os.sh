#!/bin/bash
# Install vendored T3OS v0.0.9 userspace into an Ubuntu 26.04 image.
# Bare-metal install, kernel, disk, Wi-Fi, Tailscale join, and pairing stay out.
set -euo pipefail

vendor="${1:-/tmp/t3os-vendor}"
export DEBIAN_FRONTEND=noninteractive

. "${vendor}/root/usr/local/lib/t3os/packages.sh"

apt=(apt-get -y -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold)

install -d -m 755 /etc/t3os /var/lib/t3os /usr/local/share/t3os-vendor
cp -a "${vendor}/root/." /
install -m 755 "${vendor}/bin/t3os-doctor" /usr/local/bin/t3os-doctor
install -m 755 "${vendor}/stick/install-linux-user.sh" /usr/local/share/t3os/install-linux-user.sh
install -m 644 "${vendor}/T3OS-LICENSE" /usr/local/share/t3os-vendor/T3OS-LICENSE
install -m 644 "${vendor}/SOURCE" /usr/local/share/t3os-vendor/SOURCE
install -m 644 "${vendor}/VERSION" /usr/local/share/t3os-vendor/VERSION
install -m 644 "${vendor}/VERSION" /etc/t3os/VERSION

cat >/etc/t3os/settings <<'EOF'
T3OS_USER=vscode
T3OS_HOSTNAME=ror-ubuntu-t3os
T3CODE_CHANNEL=stable
T3OS_INSTALL_PING=0
T3OS_LOCK_PASSWORD=0
EOF
chmod 644 /etc/t3os/settings

# Image history names the vendored upstream pin. Runtime pairing is never stored here.
python3 - <<'PY'
import json
from pathlib import Path
Path("/var/lib/t3os/history.jsonl").write_text(json.dumps({
    "kind": "install",
    "version": "0.0.9",
    "stage": "alpha",
    "commit": "2b17de38f45af57be3c2e8f70dbcfa25ea952628",
    "modified": True,
    "time": "2026-12-26T00:00:00Z",
    "source": "room-of-requirement ubuntu-t3os container image",
}) + "\n")
PY

getent group kvm >/dev/null || groupadd -r kvm
getent group render >/dev/null || groupadd -r render
usermod -aG render,video,kvm vscode || usermod -aG video vscode

"${apt[@]}" update
"${apt[@]}" install "${base_packages[@]}" "${browser_packages[@]}" nodejs npm libglib2.0-bin dbus-x11
ln -sf /usr/bin/fdfind /usr/local/bin/fd

# Screen packages, Openbox theme, Chrome, and global user-unit enablement.
/usr/local/sbin/t3os-desktop-setup --enable-services

# Playwright system libraries and browsers live outside the home volume.
npx -y playwright@latest install-deps chromium
PLAYWRIGHT_BROWSERS_PATH=/opt/ms-playwright npx -y playwright@latest install --no-remove chromium
chmod -R a+rX /opt/ms-playwright

# T3 Code CLI and runtime stay in the image; pairing state is created under ~/.t3 at runtime.
install -d -m 755 /opt/t3code /usr/local/bin
HOME=/opt/t3-install T3CODE_HOME=/opt/t3code T3CODE_INSTALL_BIN_DIR=/usr/local/bin \
    T3CODE_CHANNEL=stable sh -c 'curl -fsSL https://t3.codes/install.sh | sh'
chmod -R a+rX /opt/t3code
/usr/local/bin/t3 --version

# Extra developer tools from upstream first boot. Failures are recorded, not ignored later.
if ! HOME=/opt/t3os-user-tools bash /usr/local/share/t3os/install-linux-user.sh; then
    echo "install-t3os: upstream user tools reported missing commands" >&2
fi
if [ -d /opt/t3os-user-tools/.local/bin ]; then
    cp -a /opt/t3os-user-tools/.local/bin/. /usr/local/bin/ || true
fi

# User services must find T3, Node, and Playwright without a login shell.
cat >/etc/profile.d/ror-ubuntu-t3os.sh <<'EOF'
export PATH="$HOME/.local/bin:/usr/local/bin:$PATH"
export PLAYWRIGHT_BROWSERS_PATH="${PLAYWRIGHT_BROWSERS_PATH:-/opt/ms-playwright}"
EOF
chmod 644 /etc/profile.d/ror-ubuntu-t3os.sh

# Container sysctl is best-effort: nested hosts may not expose every key.
sysctl --system >/tmp/t3os-sysctl.log 2>&1 || true

apt-get clean
rm -rf /var/lib/apt/lists/* /opt/t3-install /tmp/chrome.deb
