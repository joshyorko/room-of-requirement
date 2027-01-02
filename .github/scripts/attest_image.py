#!/usr/bin/env python3
"""Validate SPDX evidence, then sign and verify the candidate digest and its SBOM."""

import argparse
import base64
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

from ci_policy import require

# Public Rekor rejects oversized bodies with HTTP 502 rather than 413.
# Successful attestations on this repository stayed near 21 MiB; 20 MiB leaves margin.
REKOR_BODY_LIMIT = 20 * 1024 * 1024
COSIGN_ATTEMPTS = 4


def compact_sbom(sbom):
    """Keep the package inventory and drop per-file SPDX entries.

    Syft records every owned file and a CONTAINS relationship for it. Those
    entries dominate ubuntu-t3os and push the DSSE upload past Rekor's limit.
    The full SBOM stays in the evidence artifact; this copy is what gets attested.
    """
    compact = dict(sbom)
    compact.pop("files", None)
    compact["relationships"] = [
        rel for rel in sbom.get("relationships", [])
        if not str(rel.get("spdxElementId", "")).startswith("SPDXRef-File")
        and not str(rel.get("relatedSpdxElement", "")).startswith("SPDXRef-File")
    ]
    packages = []
    for package in sbom.get("packages", []):
        item = dict(package)
        item["filesAnalyzed"] = False
        item.pop("packageVerificationCode", None)
        item.pop("hasFiles", None)
        packages.append(item)
    compact["packages"] = packages
    return compact


def estimated_rekor_body(predicate_bytes):
    """Upper-bound the DSSE upload cosign sends to Rekor for this predicate."""
    statement = predicate_bytes + b" " * 512
    payload = base64.b64encode(statement)
    return len(payload) + 2048


def run_cosign(args):
    delay = 2
    last = None
    for attempt in range(1, COSIGN_ATTEMPTS + 1):
        last = subprocess.run(["cosign", *args], capture_output=True, text=True)
        if last.stderr:
            sys.stderr.write(last.stderr)
        if last.returncode == 0:
            return
        transient = any(token in (last.stderr + last.stdout) for token in (
            "status 502", "status 503", "status 504", "502 Bad Gateway"))
        if not transient or attempt == COSIGN_ATTEMPTS:
            break
        time.sleep(delay)
        delay *= 2
    raise subprocess.CalledProcessError(last.returncode, ["cosign", *args], last.stdout, last.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    evidence = Path(os.environ["RUNNER_TEMP"]) / "image-evidence"
    predicate = evidence / "sbom.spdx.json"
    sbom = json.loads(predicate.read_text())
    require(sbom.get("spdxVersion") in ("SPDX-2.2", "SPDX-2.3")
            and sbom.get("SPDXID") == "SPDXRef-DOCUMENT"
            and isinstance(sbom.get("documentNamespace"), str)
            and sbom["documentNamespace"]
            and isinstance(sbom.get("packages"), list), "invalid SPDX SBOM")
    if args.validate_only:
        return
    plan = json.loads((evidence / "context.json").read_text())
    require(plan["image"] == os.environ["IMAGE"] and plan["digest"] == os.environ["DIGEST"],
            "SBOM evidence candidate does not match the job's digest")
    require(re.fullmatch(r"sha256:[a-f0-9]{64}", plan["digest"]), "invalid digest")
    require(re.fullmatch(r"[a-f0-9]{40}", plan["source"]), "invalid build source")
    ref = plan["image"] + "@" + plan["digest"]
    attested = evidence / "sbom.attest.spdx.json"
    attested.write_text(json.dumps(compact_sbom(sbom), separators=(",", ":")) + "\n")
    body = estimated_rekor_body(attested.read_bytes())
    require(body <= REKOR_BODY_LIMIT,
            f"attestation payload estimate {body} exceeds Rekor body limit {REKOR_BODY_LIMIT}")
    run_cosign(["sign", "--yes", ref])
    run_cosign(["attest", "--yes", "--predicate", str(attested), "--type", "spdxjson", ref])
    # The isolated SLSA generator records the triggering workflow revision.
    # A release may intentionally check out an older tagged source. Bind that
    # explicit source and the builder inputs to the same digest as well.
    build_context = evidence / "build-context.json"
    build_context.write_text(json.dumps(plan, indent=2) + "\n")
    context_type = "https://github.com/" + os.environ["GITHUB_REPOSITORY"] + "/attestations/build-context/v1"
    run_cosign(["attest", "--yes", "--predicate", str(build_context),
                "--type", context_type, ref])
    identity = (r"^https://github.com/" + re.escape(os.environ["GITHUB_REPOSITORY"])
                + r"/\.github/workflows/(build-image|build-devcontainers|release)\.yml@"
                + re.escape(os.environ["GITHUB_REF"]) + "$")
    identity_args = ["--certificate-identity-regexp", identity,
                     "--certificate-oidc-issuer", "https://token.actions.githubusercontent.com"]
    # Verification stdout contains unused payloads, including multi-megabyte SBOM
    # lines that stall Actions log processing. Keep stderr and exit checks intact.
    run_cosign(["verify", *identity_args, ref])
    run_cosign(["verify-attestation", *identity_args, "--check-claims", "--type", "spdxjson", ref])
    run_cosign(["verify-attestation", *identity_args, "--check-claims", "--type", context_type, ref])
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write(f'subject_digest={plan["digest"]}\n')


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Attestation gate failed: {exc}")
