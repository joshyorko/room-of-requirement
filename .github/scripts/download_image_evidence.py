#!/usr/bin/env python3
"""Download image evidence from this workflow attempt, or the latest earlier attempt."""

import io
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request
import zipfile

from ci_policy import require


def api(url, token):
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "room-of-requirement-ci",
    })
    with urllib.request.urlopen(request) as response:
        return response.read(), response.headers.get_content_type()


def artifacts(repository, run_id, token):
    found = []
    page = 1
    while True:
        raw, _ = api(
            f"https://api.github.com/repos/{repository}/actions/runs/{run_id}/artifacts"
            f"?per_page=100&page={page}",
            token,
        )
        batch = json.loads(raw).get("artifacts", [])
        found.extend(batch)
        if len(batch) < 100:
            return found
        page += 1


def choose(artifacts, variant, attempt):
    by_name = {item["name"]: item for item in artifacts if not item.get("expired")}
    for candidate in range(int(attempt), 0, -1):
        name = f"image-evidence-{variant}-{candidate}"
        if name in by_name:
            return by_name[name]
    raise ValueError(f"no image-evidence artifact for {variant} at attempt {attempt} or earlier")


def main():
    repository = os.environ["GITHUB_REPOSITORY"]
    run_id = os.environ["GITHUB_RUN_ID"]
    attempt = os.environ["GITHUB_RUN_ATTEMPT"]
    variant = os.environ["VARIANT"]
    token = os.environ["GH_TOKEN"]
    destination = Path(os.environ["RUNNER_TEMP"]) / "image-evidence"
    chosen = choose(artifacts(repository, run_id, token), variant, attempt)
    raw, _ = api(chosen["archive_download_url"], token)
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        archive.extractall(destination)
    require((destination / "sbom.spdx.json").is_file(), "downloaded evidence is missing the SBOM")
    print(f"downloaded {chosen['name']}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, urllib.error.URLError, zipfile.BadZipFile) as exc:
        sys.exit(f"Evidence download failed: {exc}")
