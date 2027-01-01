# syntax=docker/dockerfile:1.29@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
# Ubuntu 26.04 T3OS-inspired DevContainer. This is a separate image flavor.

FROM mcr.microsoft.com/devcontainers/base:ubuntu26.04@sha256:e15941f70f26542ef9b0ef4bb64f88b8ecdfe8c3372e730ab6e405792805e742

ARG TARGETARCH

LABEL maintainer="Josh Yorko <joshua.yorko@gmail.com>"
LABEL org.opencontainers.image.title="Room of Requirement Ubuntu T3OS"
LABEL org.opencontainers.image.description="Ubuntu 26.04 systemd DevContainer with vendored T3OS v0.0.9 userspace"
LABEL org.opencontainers.image.source="https://github.com/joshyorko/room-of-requirement"
LABEL org.opencontainers.image.licenses="MIT"
LABEL devcontainer.metadata='[{"workspaceFolder":"/workspaces/room-of-requirement","workspaceMount":"source=${localWorkspaceFolder},target=/workspaces/room-of-requirement,type=bind","containerUser":"root","remoteUser":"vscode","updateRemoteUserUID":false,"overrideCommand":false,"privileged":true,"runArgs":["--privileged","--cgroupns=private"],"remoteEnv":{"SHELL":"/bin/zsh","DOCKER_BUILDKIT":"1","XDG_RUNTIME_DIR":"/run/user/1000","DBUS_SESSION_BUS_ADDRESS":"unix:path=/run/user/1000/bus","PLAYWRIGHT_BROWSERS_PATH":"/opt/ms-playwright"}}]'

ENV LANG=C.UTF-8 \
    LC_ALL=C.UTF-8 \
    TZ=UTC \
    HOMEBREW_PREFIX=/home/linuxbrew/.linuxbrew \
    HOMEBREW_CELLAR=/home/linuxbrew/.linuxbrew/Cellar \
    HOMEBREW_REPOSITORY=/home/linuxbrew/.linuxbrew/Homebrew \
    HOMEBREW_NO_ANALYTICS=1 \
    HOMEBREW_NO_AUTO_UPDATE=1 \
    HOMEBREW_NO_INSTALL_CLEANUP=1 \
    PLAYWRIGHT_BROWSERS_PATH=/opt/ms-playwright \
    PATH="/home/linuxbrew/.linuxbrew/bin:/home/linuxbrew/.linuxbrew/sbin:/usr/local/bin:${PATH}"

USER 0

# hadolint ignore=DL3008
RUN apt-get update && \
    export DEBIAN_FRONTEND=noninteractive && \
    apt-get upgrade -y --no-install-recommends && \
    apt-get install -y --no-install-recommends \
        bash \
        build-essential \
        ca-certificates \
        curl \
        dbus \
        dbus-user-session \
        file \
        git \
        gnupg \
        just \
        jq \
        libpam-systemd \
        locales \
        ncurses-bin \
        openssh-client \
        procps \
        python3 \
        sudo \
        systemd \
        systemd-sysv \
        tzdata \
        unzip \
        util-linux \
        wget \
        zsh && \
    locale-gen C.UTF-8 && \
    rm -rf /var/lib/apt/lists/*

COPY src/common/ghostty /usr/share/ror/ghostty
COPY src/common/scripts/install-ghostty-support.sh /usr/local/bin/install-ghostty-support.sh
RUN chmod +x /usr/local/bin/install-ghostty-support.sh && \
    /usr/local/bin/install-ghostty-support.sh

RUN groupadd -f docker && \
    usermod -aG docker vscode && \
    echo "vscode ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers.d/vscode && \
    chmod 0440 /etc/sudoers.d/vscode

RUN mkdir -p /home/linuxbrew && \
    chown vscode:vscode /home/linuxbrew && \
    touch /.dockerenv && \
    su - vscode -c "NONINTERACTIVE=1 /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"" && \
    su - vscode -c "/home/linuxbrew/.linuxbrew/bin/brew update --force" && \
    su - vscode -c "/home/linuxbrew/.linuxbrew/bin/brew install starship mise zoxide" && \
    su - vscode -c "mkdir -p \
        /home/linuxbrew/.linuxbrew/var/homebrew/linked \
        /home/linuxbrew/.linuxbrew/var/homebrew/locks \
        /home/linuxbrew/.linuxbrew/Cellar \
        /home/linuxbrew/.linuxbrew/Caskroom" && \
    chmod 755 /home/linuxbrew && \
    chmod 775 /home/linuxbrew/.linuxbrew && \
    git config --system --add safe.directory /home/linuxbrew/.linuxbrew/Homebrew

COPY src/common/scripts/upgrade-debug-gem.sh /usr/local/bin/upgrade-debug-gem.sh
RUN chmod 0755 /usr/local/bin/upgrade-debug-gem.sh && \
    /usr/local/bin/upgrade-debug-gem.sh

COPY src/ubuntu-t3os/vendor/t3os /tmp/t3os-vendor
COPY src/ubuntu-t3os/scripts/install-t3os.sh /tmp/install-t3os.sh
RUN chmod 0755 /tmp/install-t3os.sh && \
    /tmp/install-t3os.sh /tmp/t3os-vendor && \
    rm -rf /tmp/t3os-vendor /tmp/install-t3os.sh

COPY src/ubuntu-t3os/scripts/runtime-setup.sh /usr/local/lib/ror/ubuntu-t3os-runtime-setup.sh
RUN chmod 0755 /usr/local/lib/ror/ubuntu-t3os-runtime-setup.sh
COPY src/ubuntu-t3os/systemd/ror-container-init.service /etc/systemd/system/ror-container-init.service
COPY src/ubuntu-t3os/systemd/ror-vscode-user-manager.service /etc/systemd/system/ror-vscode-user-manager.service
COPY src/ubuntu-t3os/systemd/user/t3code.service /etc/systemd/user/t3code.service
COPY src/ubuntu-t3os/systemd/user/t3os-display.service /etc/systemd/user/t3os-display.service

RUN mkdir -p \
        /usr/local/share/mise \
        /home/vscode/.cache/mise \
        /home/vscode/.local/share/mise \
        /home/vscode/.config/mise \
        /usr/local/etc/vscode-dev-containers \
        /usr/share/ror/config \
        /workspaces && \
    chown -R vscode:vscode /usr/local/share/mise /home/vscode/.cache /home/vscode/.local /home/vscode/.config /workspaces && \
    chmod 755 /workspaces

COPY src/common/first-run-notice.txt /usr/local/etc/vscode-dev-containers/first-run-notice.txt
COPY --chown=vscode:vscode src/common/config/.zshrc /usr/share/ror/config/.zshrc
COPY --chown=vscode:vscode src/common/config/.bashrc /usr/share/ror/config/.bashrc
COPY --chown=vscode:vscode src/common/config/.zshrc /home/vscode/.zshrc
COPY --chown=vscode:vscode src/common/config/.bashrc /home/vscode/.bashrc
COPY --chown=vscode:vscode src/common/config/starship.toml /usr/share/ror/config/starship.toml
COPY --chown=vscode:vscode src/common/config/starship.toml /home/vscode/.config/starship.toml
COPY --chown=vscode:vscode src/common/config/mise.toml /usr/share/ror/config/mise.toml
COPY --chown=vscode:vscode src/common/config/mise.toml /home/vscode/.config/mise/config.toml
COPY --chown=vscode:vscode src/common/post-create.sh /usr/local/bin/devcontainer-post-create.sh
COPY --chown=vscode:vscode src/common/scripts/mise-seed-cache.sh /usr/local/bin/mise-seed-cache.sh
COPY --chown=vscode:vscode src/common/scripts/seed-vscode-home.sh /usr/local/bin/seed-vscode-home.sh
COPY --chown=vscode:vscode src/common/scripts/ror-brew-download.sh /usr/local/bin/ror-brew-download.sh
COPY src/common/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY --chown=vscode:vscode src/common/brew /usr/share/ror/brew
COPY --chown=vscode:vscode src/common/justfile /usr/share/ror/justfile

RUN chmod +x \
        /usr/local/bin/devcontainer-post-create.sh \
        /usr/local/bin/mise-seed-cache.sh \
        /usr/local/bin/seed-vscode-home.sh \
        /usr/local/bin/ror-brew-download.sh \
        /usr/local/bin/entrypoint.sh && \
    chmod 644 /usr/share/ror/justfile && \
    printf '#!/bin/bash\nexec just --justfile /usr/share/ror/justfile --working-directory /usr/share/ror "$@"\n' > /usr/local/bin/ujust && \
    chmod +x /usr/local/bin/ujust && \
    # /usr/local/bin/systemctl is a Microsoft stub unless systemd is PID 1.
    SYSTEMD_OFFLINE=1 /usr/bin/systemctl mask getty@tty1.service systemd-modules-load.service && \
    SYSTEMD_OFFLINE=1 /usr/bin/systemctl enable ror-container-init.service ror-vscode-user-manager.service && \
    SYSTEMD_OFFLINE=1 /usr/bin/systemctl --global enable \
        t3os-display.service t3os-wm.service t3os-panel.service \
        t3os-spaced.service t3code.service && \
    test -x /usr/lib/systemd/systemd && \
    test -f /usr/lib/systemd/system/systemd-logind.service && \
    test -f /usr/lib/systemd/system/user@.service && \
    test -f /usr/lib/systemd/system/user-runtime-dir@.service

ENV HOME=/home/vscode \
    SHELL=/bin/zsh \
    ROR_IMAGE_VARIANT=ubuntu-t3os \
    PATH="/home/linuxbrew/.linuxbrew/bin:/home/linuxbrew/.linuxbrew/sbin:/usr/local/bin:${PATH}"

WORKDIR /workspaces

ENTRYPOINT ["/usr/lib/systemd/systemd"]
CMD ["--system", "--unit=multi-user.target"]
STOPSIGNAL SIGRTMIN+3
