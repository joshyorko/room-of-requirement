# syntax=docker/dockerfile:1.29@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
# Modular DevContainer Architecture: Wolfi OS + Homebrew Base
# Tools installed via devcontainer features, not Dockerfile
# Spec: specs/001-modular-devcontainer-architecture/

# ============================================================================
# ARG PINS: Base image version
# ============================================================================
# Wolfi base image - kept current by maintenance robot for security patches
ARG WOLFI_BASE_IMAGE=cgr.dev/chainguard/wolfi-base:latest@sha256:08fde33c72c0d405d41a7176291e445d12572ce9adc8fe494aa0be6e92f826a5
# Official Docker CLI image used to override Wolfi's CLI binary while Wolfi's
# docker-cli package is still built with a vulnerable Go stdlib revision.
ARG DOCKER_CLI_IMAGE=docker:29.10.2-cli@sha256:cc8dfc3346c62e18fef4a763004e6a4a09edbe23c2796b5a531bc416fea27439

# Upstream Docker CLI binary pinned to the newest published Docker CLI image.
# Grype ignores the remaining stdlib CVE in /usr/bin/docker until Docker ships
# a rebuilt CLI with a fixed Go toolchain.
ARG ROR_GO_BUILDER_IMAGE=golang:1.27.5-trixie@sha256:0927a69e8e51ee2a7c8a9eebd81faf0dc9b363f3192a7e84f8c9b41635565f3c

# Rebuild embedded Go dependencies before any runtime image is assembled.
FROM ${ROR_GO_BUILDER_IMAGE} AS container-tools-build
RUN apt-get update && \
    apt-get install -y --no-install-recommends python3 && \
    rm -rf /var/lib/apt/lists/*
COPY src/common/container-tools /build/container-tools
ENV GOPATH=/root/go
RUN --mount=type=cache,target=/root/go/pkg/mod \
    --mount=type=cache,target=/root/.cache/go-build \
    python3 /build/container-tools/build.py --output /out


# Keep native signing/storage libraries on Wolfi's own ABI.
FROM ${WOLFI_BASE_IMAGE} AS container-tools-native
RUN apk add --no-cache \
    btrfs-progs-dev \
    build-base \
    curl \
    gpgme-dev \
    libseccomp-dev \
    pkgconf \
    python-3.15 \
    sqlite-dev
RUN apk add --no-cache systemd-dev
COPY --from=container-tools-build /usr/local/go /usr/local/go
ENV PATH="/usr/local/go/bin:${PATH}"
COPY src/common/container-tools /build/container-tools
RUN --mount=type=cache,target=/root/go/pkg/mod \
    --mount=type=cache,target=/root/.cache/go-build \
    python3 /build/container-tools/build.py --output /out --wolfi

FROM ${DOCKER_CLI_IMAGE} AS docker-cli-upstream

# ============================================================================
# STAGE 1: Base Image with System Packages
# ============================================================================
FROM ${WOLFI_BASE_IMAGE} AS base

ARG TARGETARCH

LABEL maintainer="Josh Yorko <joshua.yorko@gmail.com>"
LABEL org.opencontainers.image.title="Room of Requirement"
LABEL org.opencontainers.image.description="Modular DevContainer with Wolfi OS - tools via features"
LABEL org.opencontainers.image.source="https://github.com/joshyorko/room-of-requirement"
LABEL devcontainer.metadata='[{"remoteUser":"vscode","overrideCommand":false,"privileged":true,"runArgs":["--privileged"],"remoteEnv":{"SHELL":"/bin/zsh","DOCKER_BUILDKIT":"1","DEV_CONTAINERS_SKIP_GCOMPAT_INSTALL":"true"}}]'

# UTF-8 locale and timezone
# DEV_CONTAINERS_SKIP_GCOMPAT_INSTALL prevents VS Code from trying to install gcompat
# (Wolfi uses native glibc, not musl - gcompat is not needed and doesn't exist in Wolfi repos)
ENV LANG=C.UTF-8 \
    LC_ALL=C.UTF-8 \
    TZ=UTC \
    DEV_CONTAINERS_SKIP_GCOMPAT_INSTALL=true


# Install system packages (minimal set for devcontainer features to work)
# Security: Use fixed versions where available, keep minimal footprint
# NOTE: Wolfi uses native glibc (not musl like Alpine), so gcompat is NOT needed
# VS Code Server works directly without compatibility layers
RUN apk add --no-cache \
    bash \
    ca-certificates \
    coreutils \
    curl \
    findutils \
    git \
    bubblewrap \
    glibc \
    glibc-locales \
    just \
    jq \
    so:libcrypto.so.3 \
    so:libssl.so.3 \
    libstdc++ \
    ncurses \
    openssh-client \
    posix-libc-utils \
    procps \
    shadow \
    sudo \
    tini \
    tzdata \
    util-linux \
    wget \
    zsh \
    # Official Wolfi Docker-in-Docker packages (from Chainguard)
    # docker-dind-compat provides dind support used by dockerd-entrypoint.sh
    # for cgroup v2 nesting setup (required for k3d/kind delegation).
    docker \
    docker-dind \
    docker-dind-compat \
    dockerd-oci-entrypoint \
    fuse-overlayfs \
    podman-6.0 \
    crun \
    libkrun \
    buildah \
    skopeo \
    shadow-subids \
    mount \
    iptables-nft \
    iptables-wrappers \
    nftables \
    # Playwright and browser dependencies (headless Chromium support)
    # Playwright installed via Wolfi package for proper system integration
    # Based on wolfi-dev/os chromium.yaml runtime dependencies
    alsa-lib \
    at-spi2-core \
    cairo \
    cups-libs \
    dbus-libs \
    font-opensans \
    fontconfig \
    gdk-pixbuf \
    gtk-3 \
    libdrm \
    libnss \
    libnspr \
    libx11 \
    libxcb \
    libxcomposite \
    libxcursor \
    libxdamage \
    libxext \
    libxfixes \
    libxkbcommon \
    libxrandr \
    libxshmfence \
    mesa \
    mesa-gbm \
    mesa-glx \
    nss \
    pango \
    playwright \
    xdg-utils && \
    # Verify critical security tools
    curl --version && \
    git --version

# Replace only the Docker CLI binary. Keep Wolfi's dockerd/DinD packages, but
# use the upstream CLI while Wolfi's package still embeds vulnerable go1.25.8.
COPY --from=docker-cli-upstream /usr/local/bin/docker /usr/bin/docker
RUN docker --version

# ============================================================================
# STAGE 2: User Setup
# ============================================================================
FROM base AS users

# Create docker group and vscode user (UID 1000)
RUN groupadd -g 999 docker && \
    groupadd -g 1000 vscode && \
    useradd -m -u 1000 -g vscode -G docker -s /bin/zsh vscode && \
    if ! grep -q '^vscode:' /etc/subuid; then echo "vscode:100000:65536" >> /etc/subuid; fi && \
    if ! grep -q '^vscode:' /etc/subgid; then echo "vscode:100000:65536" >> /etc/subgid; fi && \
    chmod u+s /usr/bin/newuidmap /usr/bin/newgidmap && \
    echo "vscode ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers.d/vscode && \
    chmod 0440 /etc/sudoers.d/vscode

# ============================================================================
# STAGE 3: Homebrew Foundation (required for ror-cli-tools feature)
# ============================================================================
FROM users AS homebrew

# Install Homebrew build dependencies + Ruby runtime dependencies
# Security: Only install what's strictly necessary for Homebrew to function
# Runtime libraries (libffi, zlib, yaml, readline) needed for mise to compile Ruby and gems
# ncurses-dev added for Ruby 3.4.7 compilation (required for irb/readline)
# Pin the package floor because the generic ruby-dev alias resolved to vulnerable 3.3.6-r3.
RUN apk add --no-cache \
    build-base \
    libffi \
    libffi-dev \
    ncurses-dev \
    openssl \
    openssl-dev \
    readline \
    readline-dev \
    'ruby-3.3-dev>=3.3.12-r10' \
    yaml \
    yaml-dev \
    zlib \
    zlib-dev \
    procps \
    git-daemon && \
    # Verify OpenSSL for security
    openssl version && \
    # Wolfi ruby-dev can miss /usr/lib/libruby.so, but native gem builds link with -lruby.
    # Ensure the unversioned linker name exists when versioned libruby shared objects are present.
    if [ ! -e /usr/lib/libruby.so ]; then \
        ruby_shared=""; \
        for candidate in /usr/lib/libruby.so.[0-9]*; do \
            [ -e "${candidate}" ] || continue; \
            ruby_shared="${candidate}"; \
        done; \
        if [ -n "${ruby_shared}" ]; then \
            ln -s "$(basename "${ruby_shared}")" /usr/lib/libruby.so; \
        fi; \
    fi

# Homebrew environment and PATH
# NOTE: PATH must include Homebrew bin directories early so all subsequent commands
# (including mise, brew, and any shims created by mise) can find required tools
# RUBY_CFLAGS: Workaround for GCC 15 optimization bug causing segfault in Ruby 3.4.7 compilation
ENV HOMEBREW_PREFIX=/home/linuxbrew/.linuxbrew \
    HOMEBREW_CELLAR=/home/linuxbrew/.linuxbrew/Cellar \
    HOMEBREW_REPOSITORY=/home/linuxbrew/.linuxbrew/Homebrew \
    HOMEBREW_NO_ANALYTICS=1 \
    HOMEBREW_NO_AUTO_UPDATE=1 \
    HOMEBREW_NO_INSTALL_CLEANUP=1 \
    RUBY_CFLAGS="-O1" \
    PATH="/home/linuxbrew/.linuxbrew/bin:/home/linuxbrew/.linuxbrew/sbin:${PATH}"

# Install Homebrew and the always-on shell foundation as their final owner.
# Heavier curated tool bundles, including bbrew, stay opt-in through ujust recipes.
RUN mkdir -p /home/linuxbrew && \
    chown vscode:vscode /home/linuxbrew && \
    touch /.dockerenv && \
    su - vscode -c "NONINTERACTIVE=1 /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"" && \
    su - vscode -c "/home/linuxbrew/.linuxbrew/bin/brew update --force" && \
    su - vscode -c "/home/linuxbrew/.linuxbrew/bin/brew install starship mise zoxide passt" && \
    su - vscode -c "mkdir -p \
        /home/linuxbrew/.linuxbrew/var/homebrew/linked \
        /home/linuxbrew/.linuxbrew/var/homebrew/locks \
        /home/linuxbrew/.linuxbrew/Cellar \
        /home/linuxbrew/.linuxbrew/Caskroom" && \
    chmod 755 /home/linuxbrew && \
    chmod 775 /home/linuxbrew/.linuxbrew && \
    git config --system --add safe.directory /home/linuxbrew/.linuxbrew/Homebrew

# ============================================================================
# Prepare mise cache directories for post-create runtime hydration
# ============================================================================
RUN mkdir -p \
    /usr/local/share/mise \
    /home/vscode/.cache/mise \
    /home/vscode/.local/share/mise \
    /home/vscode/.config/mise && \
    chown -R vscode:vscode /usr/local/share/mise /home/vscode/.cache /home/vscode/.local /home/vscode/.config

# ============================================================================
# STAGE 4: Final Image (Optimized for size - heavy tools installed on demand)
# ============================================================================
FROM homebrew AS runtime

# Switch to root for system operations
USER 0

# Security updates remain build-fatal; only stale world-file cleanup is optional.
COPY --chmod=0755 src/wolfi/scripts/security-update.sh /usr/local/bin/ror-security-update.sh
RUN /usr/local/bin/ror-security-update.sh

COPY --from=container-tools-native /out /usr/local/share/ror/container-tools
RUN /usr/local/share/ror/container-tools/install.sh

# Fail the image build if the OCI runtime lacks its KVM backend.
RUN crun --version | grep -F '+LIBKRUN' && test -x /usr/bin/krun
COPY src/wolfi/config/containers-krun.conf /etc/containers/containers.conf.d/50-krun.conf
COPY --chmod=0755 src/wolfi/scripts/prepare-kvm.sh /usr/local/bin/prepare-kvm.sh

# Create apk wrapper that filters out gcompat requests
# VS Code/DevPod keeps trying to install gcompat even with DEV_CONTAINERS_SKIP_GCOMPAT_INSTALL=true
# This wrapper intercepts those requests and silently ignores gcompat
RUN mv /sbin/apk /sbin/apk.real
COPY --chmod=0755 src/wolfi/scripts/apk-wrapper.sh /sbin/apk

# Copy first run notice for VS Code to display
RUN mkdir -p /usr/local/etc/vscode-dev-containers
COPY src/common/first-run-notice.txt /usr/local/etc/vscode-dev-containers/first-run-notice.txt

COPY src/common/ghostty /usr/share/ror/ghostty
COPY src/common/scripts/install-ghostty-support.sh /usr/local/bin/install-ghostty-support.sh
RUN chmod +x /usr/local/bin/install-ghostty-support.sh && \
    apk add --no-cache script && \
    /usr/local/bin/install-ghostty-support.sh

# Copy shell configuration (backup to /usr/share/ror/config/ survives home volume mounts)
RUN mkdir -p /usr/share/ror/config /etc/docker /home/vscode/.config/containers && \
    chown vscode:vscode /home/vscode/.config/containers
COPY --chown=vscode:vscode src/common/config/.zshrc /usr/share/ror/config/.zshrc
COPY --chown=vscode:vscode src/common/config/.bashrc /usr/share/ror/config/.bashrc
COPY --chown=vscode:vscode src/common/config/.zshrc /home/vscode/.zshrc
COPY --chown=vscode:vscode src/common/config/.bashrc /home/vscode/.bashrc

# Copy starship configuration (shared by bash and zsh)
COPY --chown=vscode:vscode src/common/config/starship.toml /usr/share/ror/config/starship.toml
COPY --chown=vscode:vscode src/common/config/starship.toml /home/vscode/.config/starship.toml

# Copy mise configuration (global config for default tool versions)
COPY --chown=vscode:vscode src/common/config/mise.toml /usr/share/ror/config/mise.toml
COPY --chown=vscode:vscode src/common/config/mise.toml /home/vscode/.config/mise/config.toml
COPY src/wolfi/config/containers-storage.conf /usr/share/ror/config/containers-storage.conf
COPY --chown=vscode:vscode src/wolfi/config/containers-storage.conf /home/vscode/.config/containers/storage.conf
COPY src/common/config/docker-daemon.json /etc/docker/daemon.json
COPY --chown=vscode:vscode src/common/scripts/seed-vscode-home.sh /usr/local/bin/seed-vscode-home.sh

# Copy post-create script for pre-built image usage
COPY --chown=vscode:vscode src/common/post-create.sh /usr/local/bin/devcontainer-post-create.sh
RUN chmod +x /usr/local/bin/devcontainer-post-create.sh

# Copy mise cache seeding script (instant startup for runtimes)
COPY --chown=vscode:vscode src/common/scripts/mise-seed-cache.sh /usr/local/bin/mise-seed-cache.sh
RUN chmod +x /usr/local/bin/mise-seed-cache.sh

# Seed image defaults into a mounted standard user home without overwriting it.
RUN chmod +x /usr/local/bin/seed-vscode-home.sh

# Copy shared Docker daemon starter with DevPod overlay-backed storage detection
COPY --chown=vscode:vscode src/common/scripts/ror-docker-start.sh /usr/local/bin/ror-docker-start.sh
RUN chmod +x /usr/local/bin/ror-docker-start.sh

# Copy Homebrew helper scripts
COPY --chown=vscode:vscode src/common/scripts/ror-brew-download.sh /usr/local/bin/ror-brew-download.sh
RUN chmod +x /usr/local/bin/ror-brew-download.sh

# Copy entrypoint wrapper for Docker-in-Docker (handles both DevPod and Codespaces)
COPY src/common/entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

# Copy justfile and Brewfiles for Bluefin-style commands (ujust bbrew, etc.)
# Using /usr/share/ror/ for persistence across container restarts (not /tmp)
COPY --chown=vscode:vscode src/common/brew /usr/share/ror/brew
COPY --chown=vscode:vscode src/common/justfile /usr/share/ror/justfile
RUN chmod 644 /usr/share/ror/justfile && \
    printf '#!/bin/bash\nexec just --justfile /usr/share/ror/justfile --working-directory /usr/share/ror "$@"\n' > /usr/local/bin/ujust && \
    chmod +x /usr/local/bin/ujust

# Create workspace and cache directories with restricted permissions
RUN mkdir -p \
    /home/vscode/.cache \
    /home/vscode/.local/share \
    /home/vscode/.config/mise \
    /workspaces && \
    chown vscode:vscode \
        /home/vscode \
        /home/vscode/.cache \
        /home/vscode/.local \
        /home/vscode/.local/share \
        /home/vscode/.config \
        /home/vscode/.config/mise \
        /workspaces && \
    chmod 755 /workspaces
    # NOTE: Keeping build-base/gcc and all *-dev packages for Ruby compilation via mise
    # Ruby 3.4.7 requires: libffi-dev, ncurses-dev, openssl-dev, readline-dev, yaml-dev, zlib-dev
    # GCC 15 requires RUBY_CFLAGS="-O1" to avoid segfault in search_nonascii during make

# Switch to vscode user (satisfies Hadolint DL3002)
# Docker-in-Docker is handled by entrypoint.sh which uses sudo to start dockerd
USER 1000

RUN --mount=type=bind,source=src/common/check-openssl.c,target=/check-openssl.c \
    --mount=type=tmpfs,target=/tmp \
    /usr/bin/cc /check-openssl.c -ldl -o /tmp/check-openssl && /tmp/check-openssl

# Environment
ENV HOME=/home/vscode \
    SHELL=/bin/zsh \
    PATH="/home/linuxbrew/.linuxbrew/bin:/home/linuxbrew/.linuxbrew/sbin:/usr/local/bin:${PATH}"

# Brewfiles are available at /usr/share/ror/brew/ for on-demand installation
# Run: ujust bbrew (TUI selector) or ujust brew-install-all (install everything)

WORKDIR /workspaces

# Entrypoint wrapper starts dockerd via sudo, then runs CMD as vscode user
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["sleep", "infinity"]

# Optional systemd runtime. Keep it before the final stage so unqualified
# Dockerfile builds continue to select the original non-systemd image.
FROM runtime AS wolfi-systemd

USER 0
RUN apk add --no-cache dbus linux-pam systemd systemd-systemctl systemd-logind-service && \
    test -x /usr/lib/systemd/systemd-logind && \
    test -f /usr/lib/systemd/system/systemd-logind.service && \
    test -f /usr/lib/systemd/system/user@.service && \
    test -f /usr/lib/systemd/system/user-runtime-dir@.service
COPY src/wolfi/systemd/ror-container-init.service /etc/systemd/system/ror-container-init.service
COPY src/wolfi/systemd/ror-docker.service /etc/systemd/system/ror-docker.service
COPY src/wolfi/systemd/ror-vscode-user-manager.service /etc/systemd/system/ror-vscode-user-manager.service
# Containers do not provide the host virtual console expected by tty1's getty.
RUN systemctl mask getty@tty1.service && \
    systemctl enable ror-container-init.service ror-docker.service \
        ror-vscode-user-manager.service

ENV ROR_IMAGE_VARIANT=wolfi-systemd
LABEL devcontainer.metadata='[{"containerUser":"root","remoteUser":"vscode","updateRemoteUserUID":false,"overrideCommand":false,"privileged":true,"runArgs":["--privileged","--cgroupns=private"],"remoteEnv":{"XDG_RUNTIME_DIR":"/run/user/1000","DBUS_SESSION_BUS_ADDRESS":"unix:path=/run/user/1000/bus"}}]'
ENTRYPOINT ["/usr/lib/systemd/systemd"]
CMD ["--system", "--unit=multi-user.target"]
STOPSIGNAL SIGRTMIN+3

# Preserve the original target as the default for raw builds and current users.
FROM runtime AS final
