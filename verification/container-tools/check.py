"""Exhaust a finite bundle domain against the production Bash installer."""

import hashlib
import itertools
import json
import os
from pathlib import Path
import subprocess
import tempfile

INSTALLER = Path(__file__).resolve().parents[2] / "src/common/container-tools/install.sh"
STATIC = {
    "docker-compose": "/usr/local/bin/docker-compose",
    "docker-buildx": "/usr/libexec/docker/cli-plugins/docker-buildx",
    "containerd": "/usr/bin/containerd",
    "ctr": "/usr/bin/ctr",
    "containerd-shim-runc-v2": "/usr/bin/containerd-shim-runc-v2",
}
APKS = ["buildah-1.45.2", "podman-6.0-6.1.3", "skopeo-1.24.1"]


def artifact(path, **fields):
    return dict(path=path, sha256=hashlib.sha256(path.encode()).hexdigest(), **fields)


def cases(expected, other):
    domain = expected + other
    for mask in range(1 << len(domain)):
        rows = [row for i, row in enumerate(domain) if mask & (1 << i)]
        yield "subset", [rows], rows == expected
    for rows in itertools.permutations(expected):
        yield "order", [rows], True
    for i, row in enumerate(expected):
        yield "duplicate", [expected + [row]], False
        for field, value in [("sha256", "0" * 64), ("destination", "/usr/bin/docker")]:
            changed = expected.copy()
            changed[i] = dict(row, **{field: value})
            yield field, [changed], False
    for pair in itertools.product([expected, other, []], repeat=2):
        yield "two documents", pair, False


def verify(work):
    root, bundle, commands = (work / name for name in ("root", "bundle", "commands"))
    (root / "etc").mkdir(parents=True)
    commands.mkdir()
    log = work / "calls"
    for name in ("apk", "install", "ln"):
        stub = commands / name
        stub.write_text('#!/bin/bash\nprintf "%s\\n" "${0##*/}" >> "$CALLS"\n')
        stub.chmod(0o755)
    env = dict(PATH=f"{commands}:{os.environ['PATH']}", CALLS=str(log), TMPDIR=str(work),
               ROR_CONTAINER_TOOLS_ROOT=str(root), ROR_CONTAINER_TOOLS_BUNDLE=str(bundle))
    static = [artifact("bin/" + name, destination=dest) for name, dest in STATIC.items()]
    apks = [artifact(f"apk/{name}-r1000.apk") for name in APKS]
    for row in static + apks:
        path = bundle / row["path"]
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(row["path"])

    count = failures = 0
    for system, expected, other in [("wolfi", apks, static), ("debian", static, apks)]:
        (root / "etc/os-release").write_text(f"ID={system}\n")
        for kind, documents, valid in cases(expected, other):
            count += 1
            log.write_text("")
            manifest = "\n".join(json.dumps(dict(go_version="go1.27.5", x_net_version="v0.60.0",
                                                  artifacts=rows)) for rows in documents)
            (bundle / "manifest.json").write_text(manifest + "\n")
            run = subprocess.run(["bash", str(INSTALLER)], env=env, cwd=work,
                                 text=True, capture_output=True, timeout=10)
            calls = log.read_text().splitlines()
            if valid:
                route = (calls == ["apk", "install"] if system == "wolfi" else
                         calls.count("install") >= len(static) + 1 and "apk" not in calls)
                passed = run.returncode == 0 and route
            else:
                passed = run.returncode > 0 and not calls
            if not passed:
                failures += 1
                if failures <= 16:
                    paths = [[row["path"] for row in rows] for rows in documents]
                    print(f"FAIL {system} {kind} {paths} exit={run.returncode} calls={calls}")
                    if run.stderr:
                        print(run.stderr.strip()[:300])
    print(f"{count} cases, {failures} violations")
    return int(bool(failures))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="codex-container-tools-") as directory:
        raise SystemExit(verify(Path(directory)))
