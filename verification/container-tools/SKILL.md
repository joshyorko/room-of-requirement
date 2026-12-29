---
name: verify-container-tools
description: Exhaustively check bounded container-tool manifests against the actual Wolfi and static installers after package, validation, checksum, or routing changes.
---

# Verify container-tool bundle admission

Before invoking apk, install, or ln, the installer must accept exactly one
complete manifest for the target OS and verify every artifact's checksum.
Otherwise an invalid bundle can reach a package transaction or replace a tool.

## Run from the repository root

Use Linux with Python 3.14.10, Bash 5.3.20, jq 1.8.2 and GNU coreutils.
The original check used the distribution build reporting jq-1.8.2-dirty.
No network, Docker daemon, root access or third-party Python packages are needed.

```sh
python3 -B verification/container-tools/check.py
```

The checker runs the real installer with temporary roots, synthetic payloads
and PATH recorders for apk, install and ln. It never needs a real APK.
Review any change that introduces absolute commands, sudo, or a different
write path before running. The harness is not a sandbox.

Exit 0 requires all cases to pass. Exit 1 with a violation count means a
mismatch. Inspect the first case, exit status and recorded calls. A rejection
after an attempted write still fails. Treat missing tools, timeouts and
tracebacks as blocked. Check a valid order first to rule out setup failure.

## Scope and bounds

Source synchronization baseline: `a56fec0bc23e34683923e23c8cbbce9f82585ab9`.

- `src/common/container-tools/build.py`, `build_bundle` writes one JSON
  object. Check its artifact paths and destinations against `sources.json`,
  `DESTINATIONS` and the independent fixtures in `check.py`.
- `src/common/container-tools/install.sh` covers OS detection, jq admission,
  TSV expansion, checksum validation, and dispatch to installer commands.
- `check.py`, `cases` enumerates each subset of eight artifacts in fixed order
  on both roots, every permutation of each complete native set, and one
  duplicate, bad checksum or wrong destination at every native position.
  It also checks every ordered pair of native, foreign and empty manifests.
  Debian represents the shared static branch. Valid paths must reach the
  expected command family. No rejected input may reach a recorded command.

The bound is 680 executions including overlapping positive controls. This
does not exhaust JSON strings, arbitrary versions, filesystem races, links,
other OS identifiers or streams longer than two documents. It does not
check all command arguments, package contents, transaction success,
provenance, CVEs, or runtime behavior. The builder normally emits one object.

## Interpret and maintain

At the sync commit six two-document streams reach installer commands.
The last valid object determines jq -e success, but the TSV pass emits rows
from both objects. These findings must remain failures until fixed.
Compare the records with both jq invocations before attributing a new
mismatch to product code. Check whether a changed contract is intentional
before modifying the fixture set.

For a sensitivity check copy only this directory and the installer into
scratch under their original relative paths. In that copy remove the
checksum mismatch branch and run the same command. Expect eight additional
sha256 violations. Discard the copy and rerun the unmodified checker.
Use /maintain-formal-verification-skill after source changes. Advance the
baseline only after tracing the code, reviewing bounds and explaining each
result. Never whitelist a known failure.
