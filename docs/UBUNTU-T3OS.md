# Ubuntu 26.04 T3OS image

`ubuntu-t3os` is a separate Room of Requirement image. It keeps the existing
Ubuntu Noble, Debian, Wolfi, and Wolfi systemd images unchanged.

The image uses Ubuntu 26.04, runs systemd as PID 1 with the same container
isolation as `wolfi-systemd` (`--privileged` and `--cgroupns=private`), and
vendors T3OS v0.0.9 userspace: Xvnc/Openbox, per-thread virtual displays,
isolated Chrome profiles, the desktop MCP server, Playwright, and T3 Code.

Bare-metal install, ISO creation, disk repartitioning, host kernel updates,
Wi-Fi, Tailscale join, and hardware recovery are excluded. VNC passwords and
T3 pairing state are created at runtime and are not stored in the image.

Build:

```bash
devcontainer build --workspace-folder . \
  --config src/ubuntu-t3os/.devcontainer/devcontainer.json
```

The vendored upstream files come from
[pingdotgg/t3os](https://github.com/pingdotgg/t3os) tag `v0.0.9`
(`2b17de38f45af57be3c2e8f70dbcfa25ea952628`) and keep the upstream MIT license.
