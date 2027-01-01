#!/bin/bash
# Check the space-allocation model and the destroy() order in the real daemon.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 "${here}/check-order.py"
jar="${TLC_JAR:-}"
if [[ -z "${jar}" ]]; then
    jar="$(find /home/ubuntu/.local/share/mise -name tla2tools.jar 2>/dev/null | head -n 1 || true)"
fi
if [[ -z "${jar}" || ! -f "${jar}" ]]; then
    echo "TLC jar not found. Install the checker once with the statechart skill, or set TLC_JAR." >&2
    exit 2
fi
scratch="$(mktemp -d /tmp/t3os-space-tlc.XXXXXX)"
trap 'rm -rf "${scratch}"' EXIT
cp "${here}/Spaces.tla" "${here}/Spaces.cfg" "${scratch}/"
java -XX:+UseParallelGC -cp "${jar}" tlc2.TLC -workers 1 -config "${scratch}/Spaces.cfg" "${scratch}/Spaces.tla"
