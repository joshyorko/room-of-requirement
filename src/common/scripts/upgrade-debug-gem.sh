#!/bin/bash
# Replace debug gems older than 1.11.2. Homebrew's portable Ruby ships 1.11.1,
# and Wolfi's system Ruby ships 1.9.2. Both are covered by GHSA-7r39-x8rp-x2hf
# and GHSA-wg5r-4h8f-3w25; 1.11.2 is the published fix.
set -euo pipefail

readonly target="1.11.2"
readonly gem_sha256="8f124b8f1811a1f02b28087fea6febd663176311ff378e148fbdffbcf001b894"
readonly portable_gem="/home/linuxbrew/.linuxbrew/Homebrew/Library/Homebrew/vendor/portable-ruby/current/bin/gem"

version_lt() {
    local have="$1"
    [[ "${have}" != "${target}" ]] &&
        [[ "$(printf '%s\n' "${have}" "${target}" | sort -V | head -n1)" == "${have}" ]]
}

installed_debug_versions() {
    local gem_bin="$1"
    "${gem_bin}" list '^debug$' --local --quiet |
        sed -n 's/^debug (\([^)]*\)).*/\1/p' |
        tr ',' '\n' |
        tr -d ' '
}

upgrade_gem_bin() {
    local gem_bin="$1"
    local version gem_file
    [[ -x "${gem_bin}" ]] || return 0
    gem_file=""
    while IFS= read -r version; do
        [[ -n "${version}" ]] || continue
        version_lt "${version}" || continue
        if [[ -z "${gem_file}" ]]; then
            gem_file="$(mktemp /tmp/debug-1.11.2.XXXXXX.gem)"
            curl -fsSL -o "${gem_file}" "https://rubygems.org/downloads/debug-${target}.gem"
            echo "${gem_sha256}  ${gem_file}" | sha256sum -c -
        fi
        "${gem_bin}" uninstall debug -v "${version}" -aIx
        "${gem_bin}" install "${gem_file}" --local --no-document
    done < <(installed_debug_versions "${gem_bin}")
    if [[ -n "${gem_file}" ]]; then
        rm -f "${gem_file}"
    fi
}

upgrade_gem_bin "${portable_gem}"
if command -v gem >/dev/null 2>&1; then
    upgrade_gem_bin "$(command -v gem)"
fi

# Fail the image build if a vulnerable gemspec is still present.
while IFS= read -r gemspec; do
    version="${gemspec##*/debug-}"
    version="${version%.gemspec}"
    if version_lt "${version}"; then
        echo "upgrade-debug-gem: ${gemspec} is still older than ${target}" >&2
        exit 1
    fi
done < <(find /home/linuxbrew /usr/lib/ruby /usr/local/lib/ruby -name 'debug-*.gemspec' 2>/dev/null || true)
