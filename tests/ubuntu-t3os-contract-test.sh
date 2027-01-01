#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 - "${ROOT_DIR}" <<'PY'
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
config = json.loads((root / "src/ubuntu-t3os/.devcontainer/devcontainer.json").read_text())
dockerfile = (root / "src/ubuntu-t3os/.devcontainer/Dockerfile").read_text()
vendor = root / "src/ubuntu-t3os/vendor/t3os"

assert "ubuntu26.04@sha256:e15941f70f26542ef9b0ef4bb64f88b8ecdfe8c3372e730ab6e405792805e742" in dockerfile
assert "src/ubuntu-noble" not in dockerfile
assert "src/wolfi" not in dockerfile
assert 'ENTRYPOINT ["/usr/lib/systemd/systemd"]' in dockerfile
assert 'CMD ["--system", "--unit=multi-user.target"]' in dockerfile
assert "STOPSIGNAL SIGRTMIN+3" in dockerfile
assert "systemctl mask getty@tty1.service" in dockerfile
assert config["workspaceFolder"] == "/workspaces/room-of-requirement"
assert config["workspaceMount"] == "source=${localWorkspaceFolder},target=/workspaces/room-of-requirement,type=bind"
assert config["containerUser"] == "root"
assert config["remoteUser"] == "vscode"
assert config["updateRemoteUserUID"] is False
assert config["overrideCommand"] is False
assert "--privileged" in config["runArgs"]
assert "--cgroupns=private" in config["runArgs"]
assert "--cgroupns=host" not in config["runArgs"]
assert not any("/sys/fs/cgroup" in mount or "/var/run/docker.sock" in mount for mount in config["mounts"])

assert (vendor / "T3OS-LICENSE").is_file()
assert "v0.0.9" in (vendor / "SOURCE").read_text()
assert "2b17de38f45af57be3c2e8f70dbcfa25ea952628" in (vendor / "SOURCE").read_text()
for relative in (
    "root/usr/local/bin/t3os-space",
    "root/usr/local/lib/t3os/desktop_mcp.py",
    "root/usr/local/sbin/t3os-desktop-setup",
    "root/etc/systemd/user/t3os-display.service",
    "root/etc/systemd/user/t3os-spaced.service",
    "bin/t3os-doctor",
    "stick/install-linux-user.sh",
):
    assert (vendor / relative).is_file(), relative

# Bare-metal pieces stay out of the container image.
for forbidden in (
    "stick/flash.sh",
    "stick/late.sh",
    "root/usr/local/sbin/t3os-firstboot",
    "root/usr/local/sbin/t3os-wifi",
    "root/etc/t3os/firewall.nft",
):
    assert not (vendor / forbidden).exists(), forbidden

runtime = (root / "src/ubuntu-t3os/scripts/runtime-setup.sh").read_text()
assert "vncpasswd" in runtime
assert "pairing" in runtime.lower() or "T3 pairing" in runtime
install = (root / "src/ubuntu-t3os/scripts/install-t3os.sh").read_text()
assert "T3OS_INSTALL_PING=0" in install
assert "linux-image-generic-hwe-26.04-edge" not in install
assert "go1.27.5" in install
assert "handlebars-4.7.10.tgz" in install
assert "golang.org/x/net@v0.60.0" in install
assert "add_github_source" in install
assert "upgrade-debug-gem.sh" in dockerfile
print("Ubuntu T3OS contract tests passed")
PY
