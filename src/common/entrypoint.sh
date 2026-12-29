#!/bin/bash
# Lightweight DevContainer entrypoint.
# Docker is owned by the Dev Container Docker-in-Docker feature when present.

set -e

log() {
    echo "[Entrypoint] $*" >&2
}

run_as_root() {
    if [ "$(id -u)" -eq 0 ]; then
        "$@"
    else
        sudo "$@"
    fi
}

if command -v apk >/dev/null 2>&1; then
    run_as_root sed -i '/gcompat/d' /etc/apk/world 2>/dev/null || true
fi

if id vscode >/dev/null 2>&1 && getent group docker >/dev/null 2>&1; then
    run_as_root usermod -aG docker vscode 2>/dev/null || true
fi

# A home volume hides image-layer dotfiles. Restore only missing defaults before
# shells or lifecycle hooks run; the helper never overwrites user state.
if [ -x /usr/local/bin/seed-vscode-home.sh ]; then
    if ! /usr/local/bin/seed-vscode-home.sh 2>/dev/null; then
        log "Warning: Failed to prepare the standard vscode home"
        if [ "${ROR_SYSTEMD_CONTAINER:-0}" = "1" ]; then
            exit 1
        fi
    fi
fi

# Prepare rootless Podman without changing Docker's startup contract. The
# runtime directory follows the effective vscode UID because Dev Containers
# may remap it at launch. Persistent storage is initialized by the home seeder
# without traversing rootless container ownership mappings.
prepare_podman_runtime() {
    command -v podman >/dev/null 2>&1 || return 0
    id vscode >/dev/null 2>&1 || return 0

    local vscode_uid
    local runtime_dir
    local podman_storage
    local runtime_ready=1
    vscode_uid="$(id -u vscode)"
    runtime_dir="/run/user/${vscode_uid}"
    podman_storage="${HOME}/.local/share/containers/storage"

    if [ "${ROR_SYSTEMD_CONTAINER:-0}" = "1" ]; then
        # logind owns /run/user/$UID in the systemd flavor. Never replace its
        # runtime directory or race user-runtime-dir@ with an entrypoint chown.
        if [ ! -d "${runtime_dir}" ] || [ "$(stat -c '%u' "${runtime_dir}")" != "${vscode_uid}" ]; then
            log "Warning: logind has not prepared ${runtime_dir}; deferring runtime-dir setup"
            runtime_ready=0
        fi
    else
        run_as_root mkdir -p "${runtime_dir}" 2>/dev/null || {
            log "Warning: Failed to create Podman runtime directory"
            return 0
        }
        run_as_root chown vscode:vscode "${runtime_dir}" 2>/dev/null || \
            log "Warning: Failed to chown Podman runtime directory"
        run_as_root chmod 700 "${runtime_dir}" 2>/dev/null || \
            log "Warning: Failed to restrict Podman runtime directory"
    fi

    run_as_root mkdir -p "${podman_storage}" 2>/dev/null || {
        log "Warning: Failed to create Podman runtime or storage directories"
        return 0
    }
    if [ "$(stat -c '%u' "${podman_storage}")" = "0" ]; then
        local storage_mode
        storage_mode="$(stat -c '%a' "${podman_storage}")"
        if run_as_root chown vscode:vscode "${podman_storage}" 2>/dev/null; then
            run_as_root chmod "${storage_mode}" "${podman_storage}" 2>/dev/null || \
                log "Warning: Failed to preserve Podman storage root mode"
        else
            log "Warning: Failed to chown Podman storage root"
        fi
    fi
    if [ "${runtime_ready}" = "1" ]; then
        export XDG_RUNTIME_DIR="${runtime_dir}"
    fi

    # Delegate before user sessions can populate the cgroup root. Docker may
    # already be running, in which case its entrypoint never runs dind here.
    if [[ "${ROR_IMAGE_VARIANT:-wolfi}" == wolfi && -x /usr/bin/dind &&
          -O /sys/fs/cgroup && "$(id -u)" != 0 ]] &&
        grep -qx '0::/' /proc/1/cgroup &&
        grep -qw cpu /sys/fs/cgroup/cgroup.controllers &&
        ! grep -qw cpu /sys/fs/cgroup/cgroup.subtree_control; then
        run_as_root timeout 15 /usr/bin/dind true
    elif command -v mount >/dev/null 2>&1; then
        run_as_root mount --make-rshared / 2>/dev/null || \
            log "Warning: Could not make root mount recursively shared"
    fi
}

prepare_podman_runtime

# Wolfi supplies this helper; prepare account groups before Devsy opens sessions.
if [ -x /usr/local/bin/prepare-kvm.sh ]; then
    /usr/local/bin/prepare-kvm.sh || log "Warning: Failed to register the KVM device group"
fi

if [ "${ROR_ENTRYPOINT_INIT_ONLY:-0}" = "1" ]; then
    log "Room of Requirement systemd initialization complete"
    exit 0
fi

if [ -x /usr/local/share/docker-init.sh ] && [ "${ROR_USE_DEVCONTAINER_DOCKER_INIT:-1}" != "0" ]; then
    log "Delegating Docker startup to Dev Container Docker-in-Docker feature"
    exec /usr/local/share/docker-init.sh "$@"
fi

if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
    log "Docker ready"
elif [ -x /usr/local/bin/ror-docker-start.sh ] && command -v dockerd >/dev/null 2>&1; then
    log "Starting Docker with Room of Requirement fallback starter"
    /usr/local/bin/ror-docker-start.sh --socket /var/run/docker.sock
else
    log "Docker feature init not found; continuing without starting Docker"
fi

# Execute CMD as current user (vscode)
exec "$@"
