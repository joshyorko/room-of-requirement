# Ubuntu 26.04 T3OS image

`ubuntu-t3os` is a separate Room of Requirement image. The Ubuntu 26.04
userspace stays in this variant. Existing images only gain the shared
`debug` gem upgrade required by the Critical scan gate.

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

Ubuntu 26.04 currently ships `gh` 2.46.0, Go 1.26.8, git-lfs 3.7.1, and
handlebars 4.7.7. The image replaces those with GitHub CLI from
`cli.github.com`, Go 1.27.5, a git-lfs 3.8.1 rebuild using `golang.org/x/net`
v0.60.0, and handlebars 4.7.10. Homebrew's vendored `debug` gem is upgraded
to 1.11.2.
