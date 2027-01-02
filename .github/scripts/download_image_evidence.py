#!/usr/bin/env python3
"""Download image evidence from this workflow attempt, or the latest earlier attempt."""

import io
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile

from ci_policy import require

# urllib copies Authorization onto redirected requests. Artifact downloads
# redirect from api.github.com to a pre-signed storage host that must not
# receive GitHub credentials.
GITHUB_CREDENTIAL_HEADERS = (
    "authorization",
    "cookie",
    "proxy-authorization",
    "x-github-api-version",
)


def origin(url):
    parsed = urllib.parse.urlparse(url)
    default_port = 443 if parsed.scheme == "https" else 80
    return parsed.scheme, parsed.hostname, parsed.port or default_port


def strip_credentials(request):
    for store in (request.headers, request.unredirected_hdrs):
        for key in list(store):
            if key.lower() in GITHUB_CREDENTIAL_HEADERS:
                del store[key]


class StripCredentialsOnCrossOriginRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is None:
            return None
        if origin(req.full_url) != origin(redirected.full_url):
            strip_credentials(redirected)
        return redirected


def github_opener():
    return urllib.request.build_opener(StripCredentialsOnCrossOriginRedirect)


def github_headers(token):
    return {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "room-of-requirement-ci",
    }


def fetch(url, token):
    request = urllib.request.Request(url, headers=github_headers(token))
    with github_opener().open(request, timeout=60) as response:
        return response.read(), response.headers.get_content_type()


def require_github_api_url(url):
    parsed = urllib.parse.urlparse(url)
    require(parsed.scheme == "https" and parsed.hostname == "api.github.com",
            "GitHub API requests must stay on https://api.github.com")


def api(url, token):
    require_github_api_url(url)
    return fetch(url, token)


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


def extract_evidence(raw, destination):
    destination.mkdir(parents=True, exist_ok=True)
    root = destination.resolve()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        for info in archive.infolist():
            target = (root / info.filename).resolve()
            require(target == root or root in target.parents,
                    f"evidence archive member escapes destination: {info.filename}")
            archive.extract(info, root)
    require((destination / "sbom.spdx.json").is_file(), "downloaded evidence is missing the SBOM")


def main():
    repository = os.environ["GITHUB_REPOSITORY"]
    run_id = os.environ["GITHUB_RUN_ID"]
    attempt = os.environ["GITHUB_RUN_ATTEMPT"]
    variant = os.environ["VARIANT"]
    token = os.environ["GH_TOKEN"]
    destination = Path(os.environ["RUNNER_TEMP"]) / "image-evidence"
    chosen = choose(artifacts(repository, run_id, token), variant, attempt)
    raw, _ = api(chosen["archive_download_url"], token)
    extract_evidence(raw, destination)
    print(f"downloaded {chosen['name']}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, urllib.error.URLError, zipfile.BadZipFile) as exc:
        sys.exit(f"Evidence download failed: {exc}")
