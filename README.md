[![Open in DevPod!](https://devpod.sh/assets/open-in-devpod.svg)](https://devpod.sh/open#https://github.com/joshyorko/room-of-requirement)

# Room of Requirement 🧙

> _A multi-base DevContainer image factory with a Homebrew-first developer workflow_

**Codespaces-compatible by default. Wolfi preserved for secure/minimal experiments. Homebrew, mise, and `ujust` everywhere.**

---

## 🚀 Quick Start

### Option 1: Use the Pre-built Image (Recommended)

Add to your project's `.devcontainer/devcontainer.json`:

```json
{
  "image": "ghcr.io/joshyorko/room-of-requirement:latest"
}
```

`latest` points at the Ubuntu Noble variant, which is the default Codespaces path. Core tools `mise`, `starship`, and `zoxide` are included. Language runtimes are configured for each project; `bbrew` and additional bundles install on demand. Additional tools like `gh`, `uv`, `sqlite`, `duckdb`, `rcc`, `action-server`, `codex`, `claude-code`, `fizzy-cli-master`, and `oracle` are available via `ujust bbrew` -> select `ror`.

Variant tags:

| Tag | Variant | Purpose |
|-----|---------|---------|
| `latest` | Ubuntu Noble | Default general-purpose image |
| `codespaces` | Ubuntu Noble + DinD | Default GitHub Codespaces path |
| `ubuntu-noble` | Ubuntu Noble | Microsoft Ubuntu base |
| `ubuntu-noble-dind` | Ubuntu Noble + DinD | Explicit Docker-in-Docker alias |
| `debian-trixie` | Debian Trixie | Microsoft Debian comparison baseline |
| `wolfi` | Wolfi | Chainguard secure/minimal variant |
| `secure` | Wolfi | Secure/minimal alias |
| `wolfi-systemd` | Wolfi + systemd | Opt-in system manager and `vscode` user services |
| `ubuntu-t3os` | Ubuntu 26.04 + systemd | T3OS-inspired agent desktop, T3 Code, and isolated screens |

`wolfi-systemd` is a distinct image target and never replaces the existing
`wolfi` or `secure` tags.

`ubuntu-t3os` is a separate Ubuntu 26.04 image. It vendors T3OS v0.0.9
userspace and does not replace `ubuntu-noble` or `wolfi-systemd`. See
[Ubuntu T3OS](docs/UBUNTU-T3OS.md).

### Option 2: Open This Repository

1. Open in VS Code with Dev Containers extension
2. Click "Reopen in Container"
3. Wait for project initialization to finish, then start coding.

### Option 3: DevPod

Click the badge at the top or run:
```bash
devpod up https://github.com/joshyorko/room-of-requirement
```

For the Kubernetes PVC-backed `/home/vscode` contract, safe checksum
validation, migration notes, and rollback instructions, see
[DevPod Home Persistence](docs/DEVPOD-HOME-PERSISTENCE.md).

For the opt-in Wolfi image with real systemd and Homebrew user services, see
[Wolfi systemd](docs/WOLFI-SYSTEMD.md).

---

## 📦 Architecture Overview

```
room-of-requirement/
├── .devcontainer/                  # Default local/Codespaces entrypoint
├── src/
│   ├── ubuntu-noble/.devcontainer/ # Default Microsoft Ubuntu variant
│   ├── debian-trixie/.devcontainer # Microsoft Debian baseline
│   ├── wolfi/.devcontainer/        # Chainguard secure/minimal variant
│   ├── wolfi-systemd/.devcontainer # Opt-in Wolfi systemd configuration
│   ├── ubuntu-t3os/.devcontainer   # Ubuntu 26.04 T3OS-inspired systemd image
│   └── common/                     # Shared Brewfiles, config, scripts, ujust
└── docker-bake.hcl                 # Dockerfile-only inspection targets
```

All variants share the same Homebrew-first workflow. Base images provide OS compatibility, Homebrew provides CLI tools, mise provides language runtimes, `ujust` provides user-facing commands, and Dev Container Features provide platform plumbing such as Docker-in-Docker.

---

## 🍺 Homebrew-First Philosophy

Room of Requirement uses **Homebrew as the first-class package manager**. Instead of custom DevContainer Features for each tool, we leverage Homebrew's vast ecosystem with curated Brewfiles.

### Why Homebrew-First?

- **Simplified maintenance** - No custom install scripts to maintain
- **Faster updates** - Tools update via `brew upgrade`, not image rebuilds
- **User choice** - Install only what you need via `ujust bbrew`
- **Familiar workflow** - Standard Homebrew commands work everywhere

### Pre-installed Tools (Baked into Image)

The shell foundation is baked into the image; the bundle selector installs on demand:

| Tool | Purpose |
|------|---------|
| **mise** | Polyglot version manager (Node, Python, Go, Ruby, etc.) |
| **starship** | Cross-shell prompt with git/tool status |
| **zoxide** | Smart directory navigation (`z` command) |
| **bbrew** (on demand) | Installed by `ujust bbrew` for browsing optional Brewfile installs |


### Curated Brewfiles

The `ror` bundle is opt-in instead of installed during post-create. Install bundles using the TUI, or pre-download the RoR bundle into the Homebrew cache:

```bash
ujust bbrew          # Interactive TUI to select Brewfiles
ujust brew-install-all  # Install everything
ujust brew-download-ror # Download the RoR Brewfile artifacts without installing
```

| Brewfile | Tools Included |
|----------|----------------|
| **core** | mise, starship, zoxide, bbrew |
| **dev** | bat, eza, fd, fzf, ripgrep, jq, yq, htop, tmux, git-lfs |
| **cloud** | aws-cli, azure-cli, terraform, kubectl, helm, k9s, k3d, dagger, devspace |
| **ror** | uv, sqlite, duckdb, gh, codex, claude-code, rcc, action-server, fizzy-cli-master, oracle |

---

## 🏭 Building Variants

Inspect the Dockerfile-only build plan. These targets use local `ror-debug:*` tags and do not process Dev Container Features:

```bash
docker buildx bake --print
```

Build a raw Dockerfile layer for debugging:

```bash
docker build -f src/ubuntu-noble/.devcontainer/Dockerfile .
docker build -f src/debian-trixie/.devcontainer/Dockerfile .
docker build -f src/wolfi/.devcontainer/Dockerfile .
docker build --target wolfi-systemd -f src/wolfi-systemd/.devcontainer/Dockerfile .
docker build -f src/ubuntu-t3os/.devcontainer/Dockerfile .
```

Build a runnable image with Dev Container feature processing:

```bash
devcontainer build --workspace-folder . --config src/ubuntu-noble/.devcontainer/devcontainer.json
devcontainer build --workspace-folder . --config src/wolfi-systemd/.devcontainer/devcontainer.json
devcontainer build --workspace-folder . --config src/ubuntu-t3os/.devcontainer/devcontainer.json
```

Published GHCR images are built with `devcontainer build`, not raw `docker build`
or `docker buildx bake`, so Docker-in-Docker and other Dev Container Features are
present in image consumers such as Codespaces and DevPod.

---

## 🛠️ Tool Management with mise

Room of Requirement uses [mise-en-place](https://mise.jdx.dev/) (installed via Homebrew) for polyglot version management:

```bash
# Check active tool versions
mise list

# Install project-specific tools from .mise.toml
mise install

# Use specific versions
mise use node@20
mise use python@3.15.0
```

### Project Configuration

Create a `.mise.toml` in your project root:

```toml
[tools]
node = "20"
python = "3.12"
go = "1.22"

[env]
MY_VAR = "value"
```

Tool versions automatically switch when you `cd` into the project directory.

Project creation installs declared Brewfile, mise, and Node dependencies and fails if a required step fails. It does not run global setup tasks, upgrade package managers, or clear the npm cache. To opt into global Node, Python, Go, and Ruby defaults, run `ujust runtime-defaults`. Existing global mise configuration is preserved; remove unwanted global tool entries explicitly when moving an existing home to project-only configuration.

---

## 💎 Ruby and Rails

Ruby is opt-in. Declare it in the project mise configuration or install a global version explicitly:

```bash
mise use -g ruby@latest
mise exec -- ruby --version
mise exec -- gem install rails
```

This keeps Ruby isolated to `mise` (no `sudo gem` and no Homebrew Ruby symlink conflicts).

Optional wrappers are available if you prefer `ujust`:

```bash
ujust ruby-enable 3.4
ujust rails-enable 3.4 8.1.2
```

---

## 📋 Adding Custom Tools

### Option 1: Project-Level Brewfile

Add a `Brewfile` to your project root - it will be automatically installed on container creation:

```ruby
# Your project's Brewfile
brew "kubectl"
brew "helm"
brew "your-custom-tool"
```

### Option 2: Use Curated Brewfiles

Select from the pre-configured bundles:

```bash
ujust bbrew  # Opens TUI to select Brewfiles
```

### Option 3: Direct Homebrew

Just use Homebrew directly:

```bash
brew install <package>
brew tap <tap-name>
brew bundle --file=<path-to-Brewfile>
```

---

## 🔐 Security

### Wolfi OS Variant
- **Minimal attack surface**: Only essential packages installed
- **Rapid CVE patching**: Chainguard's security-focused distribution
- **glibc compatible**: Works with most Linux binaries (native glibc, not musl like Alpine)
  - **Note**: `gcompat` is not needed and not available in Wolfi repos
  - VS Code DevContainer gcompat installation is disabled via `DEV_CONTAINERS_SKIP_GCOMPAT_INSTALL=true`

### Supply Chain Security
- **SBOM generation**: Every image includes a Software Bill of Materials
- **Cosign signatures**: All artifacts cryptographically signed
- **CVE scanning**: Critical vulnerabilities block releases

### Docker-in-Docker
- Ubuntu Noble and Debian use the official Dev Container Docker-in-Docker feature.
- Wolfi uses Chainguard's native `docker-dind` packages.
- All Docker-capable variants use `--privileged` mode.

---

## 🏗️ Repository Structure

```
room-of-requirement/
├── .devcontainer/           # Default devcontainer, points at Ubuntu Noble
├── src/
│   ├── common/              # Shared Brewfiles, config, scripts, post-create
│   ├── ubuntu-noble/        # Default Microsoft Ubuntu variant
│   ├── debian-trixie/       # Microsoft Debian baseline variant
│   ├── wolfi/               # Chainguard secure/minimal variant
│   ├── wolfi-systemd/       # Opt-in Wolfi systemd variant
│   └── ubuntu-t3os/         # Ubuntu 26.04 T3OS-inspired systemd variant
├── docker-bake.hcl          # Dockerfile-only inspection targets
├── templates/               # Project starter templates
├── automation/              # Maintenance automation
└── specs/                   # Architecture specifications
```

---

## 🎛️ Customization Examples

### Standard Setup (Shell Foundation Included)

```json
{
  "image": "ghcr.io/joshyorko/room-of-requirement:latest"
}
```

The image includes mise, starship, and zoxide. Project configuration selects language runtimes. Use `ujust bbrew` to install its selector and additional tools from the curated Brewfiles, including the `ror` bundle.

### With Additional Kubernetes Tools

```json
{
  "image": "ghcr.io/joshyorko/room-of-requirement:latest",
  "postCreateCommand": "brew bundle --file=.devcontainer/Brewfile"
}
```

### With Project-Level Brewfile

```json
{
  "image": "ghcr.io/joshyorko/room-of-requirement:latest",
  "postCreateCommand": "brew bundle --file=Brewfile"
}
```

Create a `Brewfile` in your project root with your custom tools.

---

## 🔄 Automated Maintenance

The repository includes an RCC-powered maintenance robot that:

- Tracks PyPI package versions for the maintenance robot itself
- Updates GitHub Actions workflow dependencies
- Tracks Homebrew formula versions

```bash
# Run full maintenance
rcc run -r automation/maintenance-robot/robot.yaml -t maintenance
```

See [automation/maintenance-robot/README.md](automation/maintenance-robot/README.md) for details.

---

## 🔧 Troubleshooting

### GitHub Copilot Chat Extension Error in Codespaces

If you encounter the error `TypeError: Cannot read properties of undefined (reading 'bind')` when using GitHub Copilot Chat in Codespaces:

**Solution**: The devcontainer configuration explicitly includes the `github.copilot` and `github.copilot-chat` extensions to ensure proper initialization. If you still encounter issues:

1. **Reload the window**: Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac) and run "Developer: Reload Window"
2. **Rebuild the container**: Press `Ctrl+Shift+P` and run "Dev Containers: Rebuild Container"
3. **Check extension versions**: Ensure you're using stable (not pre-release) versions of the Copilot extensions

**Why this happens**: The Copilot Chat extension requires certain VS Code APIs to be available during initialization. Explicitly declaring the extensions in the devcontainer configuration ensures they are properly installed and initialized in the correct order.

### Mise Permission Issues in Codespaces

If you encounter permission errors when running `mise install` in GitHub Codespaces:

```bash
mise ERROR Failed to install tools: core:node@lts, core:python@latest, core:go@latest
core:node@lts: failed create_dir_all: ~/.local/share/mise/installs/node/24.13.0: Permission denied (os error 13)
```

Inspect the current identity and the affected path before changing ownership:

```bash
id
stat -c '%u:%g %a %n' ~/.local/share/mise
```

Bootstrap initializes missing paths and repairs managed mount roots without recursively rewriting existing files. Old data may belong to a previous login UID. Follow [Home Persistence](docs/DEVPOD-HOME-PERSISTENCE.md) for migration and rollback; do not recursively normalize the entire home or rootless container storage.

### Docker in DevPod

The published Ubuntu and Debian streams use the official Docker-in-Docker Dev
Container Feature. The Wolfi stream uses Docker packages baked into the image.
All published streams are expected to have `docker` on `PATH` and a daemon
started by the container entrypoint. Dev Container clients apply the declared
Docker and containerd storage volumes. Raw Docker-based probes must also place
those graph stores on suitable volumes rather than the container's writable
layer. Wolfi's fallback selects a compatible storage driver for the backing
filesystem and verifies API readiness. `docker info` and
`docker run --rm hello-world` verify the configured runtime.

Existing workspaces need the explicit storage-name migration described in
[Home Persistence](docs/DEVPOD-HOME-PERSISTENCE.md) before switching to the new
configuration. Existing volumes are retained; migration is never automatic.

The Wolfi stream also provides rootless `podman`, `buildah`, and `skopeo` for
the `vscode` user. Podman uses a separate named storage volume and the
Homebrew-provided `pasta` network helper; it does not replace the Docker CLI,
daemon, socket, or storage. Use `podman info` and `podman run --rm alpine:3.22
true` to verify the additional runtime.

### Ghostty terminals

All three image builds include Ghostty's `xterm-ghostty` terminfo entry and
image-local Bash/Zsh shell integration. Container attachment must preserve
`TERM=xterm-ghostty`; do not replace it with `xterm-256color`, mount the host's
terminfo directory, or point `TERMINFO` at a host-only path. The image does not
install the Ghostty GUI.

The support is installed at image build time, so recreate an existing
container after upgrading to an image with this change. SSH sessions launched
from Ghostty should preserve `TERM`; the RoR images already contain the entry
and other remote hosts need their own compatible terminfo installation.

Existing home dotfiles are preserved. To enable the optional integration in
a customized home, add this at the top of `.bashrc`:

```bash
if [[ $- == *i* && "${TERM:-}" == "xterm-ghostty" && "${ROR_GHOSTTY_SHELL_INTEGRATION:-1}" != 0 ]] && ! declare -F __ghostty_hook >/dev/null; then
    source /usr/share/ror/ghostty/shell-integration/bash/ghostty.bash
fi
```

For Zsh, add this to `.zshrc`:

```zsh
if [[ -o interactive && "${TERM:-}" == "xterm-ghostty" && "${ROR_GHOSTTY_SHELL_INTEGRATION:-1}" != 0 ]]; then
    source -- /usr/share/ror/ghostty/shell-integration/zsh/ghostty-integration
fi
```

Set `ROR_GHOSTTY_SHELL_INTEGRATION=0` before shell startup to opt out of the
RoR hooks. `GHOSTTY_SHELL_FEATURES` remains available for upstream optional
features; prompt markers and working-directory reporting work without it.
The host's Ghostty configuration is not forwarded automatically over SSH.
For Docker attachment from the host, use `docker exec -it -e TERM="$TERM"
<container> zsh`. Keep tmux's own `TERM` inside tmux.

---

## 📄 License

MIT License - See [LICENSE](LICENSE) for details.

---

## Why Room of Requirement?

> _"It is a room that a person can only enter when they have real need of it. Sometimes it is there, and sometimes it is not, but when it appears, it is always equipped for the seeker's needs."_

Because every developer deserves a workspace that adapts to their needs—just like magic. 🪄

### Wolfi KVM access

Wolfi explicitly installs crun/libkrun and registers `/usr/bin/krun` with
Podman. The image build checks crun's `+LIBKRUN` feature. On startup,
`src/wolfi/scripts/prepare-kvm.sh` reads the passed-through `/dev/kvm` group ID,
registers it if needed, and adds `vscode` to that group for new Devsy SSH
sessions. It never changes device ownership or permissions and refuses to add
`vscode` to group 0. If KVM is absent, the helper leaves account groups alone.

The system Podman drop-in preserves existing supplementary groups through
crun/krun, allowing rootless access to group-restricted KVM devices. It does
not select krun as the default OCI runtime or grant additional host groups.
User Podman configuration can override the system annotation list.

Consumers must request `/dev/kvm` passthrough using their provider's supported
configuration, for example `runArgs: ["--device=/dev/kvm"]` with Devsy's Docker
driver. The host must support KVM and permit device access, including nested
virtualization when applicable. Publish the updated Wolfi image before
recreating consumers; preserve existing persistent volumes. Real VM operation
and Review/Luna Factory remain unverified until tested in a fresh devcontainer.

Offline regression checks:

```bash
python3 tests/wolfi-kvm-test.py
bash tests/wolfi-podman-contract-test.sh
```
