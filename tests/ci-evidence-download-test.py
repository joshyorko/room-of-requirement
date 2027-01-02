#!/usr/bin/env python3
"""Reruns must recover image evidence uploaded by an earlier workflow attempt."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
from pathlib import Path
import sys
import tempfile
import threading
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github/scripts"))
from download_image_evidence import choose, extract_evidence, fetch


def evidence_zip():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("sbom.spdx.json", '{"spdxVersion":"SPDX-2.3"}\n')
    return buffer.getvalue()


class RecordingHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return


class EvidenceDownloadTests(unittest.TestCase):
    def test_rerun_falls_back_to_the_original_attempt(self):
        artifacts = [
            {"name": "image-evidence-ubuntu-t3os-1", "expired": False},
            {"name": "image-evidence-wolfi-1", "expired": False},
        ]
        chosen = choose(artifacts, "ubuntu-t3os", "2")
        self.assertEqual(chosen["name"], "image-evidence-ubuntu-t3os-1")

    def test_current_attempt_wins_when_it_uploaded_evidence(self):
        artifacts = [
            {"name": "image-evidence-wolfi-1", "expired": False},
            {"name": "image-evidence-wolfi-2", "expired": False},
        ]
        chosen = choose(artifacts, "wolfi", "2")
        self.assertEqual(chosen["name"], "image-evidence-wolfi-2")

    def test_artifact_redirect_does_not_forward_github_credentials(self):
        payload = evidence_zip()
        api_headers = []
        storage_headers = []

        class StorageHandler(RecordingHandler):
            def do_GET(self):
                storage_headers.append({key.lower(): value for key, value in self.headers.items()})
                if self.headers.get("Authorization"):
                    self.send_response(401)
                    self.end_headers()
                    return
                self.send_response(200)
                self.send_header("Content-Type", "application/zip")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

        storage = ThreadingHTTPServer(("127.0.0.1", 0), StorageHandler)
        storage_thread = threading.Thread(target=storage.serve_forever, daemon=True)
        storage_thread.start()
        storage_url = f"http://127.0.0.1:{storage.server_address[1]}/artifact.zip"

        class ApiHandler(RecordingHandler):
            def do_GET(self):
                api_headers.append({key.lower(): value for key, value in self.headers.items()})
                self.send_response(302)
                self.send_header("Location", storage_url)
                self.end_headers()

        api = ThreadingHTTPServer(("127.0.0.1", 0), ApiHandler)
        api_thread = threading.Thread(target=api.serve_forever, daemon=True)
        api_thread.start()
        try:
            raw, _ = fetch(f"http://127.0.0.1:{api.server_address[1]}/zip", "workflow-token")
            with tempfile.TemporaryDirectory() as temp:
                destination = Path(temp) / "image-evidence"
                extract_evidence(raw, destination)
                self.assertEqual(
                    (destination / "sbom.spdx.json").read_text(),
                    '{"spdxVersion":"SPDX-2.3"}\n',
                )
        finally:
            api.shutdown()
            storage.shutdown()
            api.server_close()
            storage.server_close()

        self.assertEqual(api_headers[0].get("authorization"), "Bearer workflow-token")
        self.assertEqual(len(storage_headers), 1)
        self.assertNotIn("authorization", storage_headers[0])
        self.assertNotIn("x-github-api-version", storage_headers[0])
        self.assertEqual(raw, payload)

    def test_archive_members_cannot_escape_the_evidence_directory(self):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            archive.writestr("../escape.txt", "nope")
            archive.writestr("sbom.spdx.json", "{}\n")
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "image-evidence"
            with self.assertRaises(ValueError):
                extract_evidence(buffer.getvalue(), destination)
            self.assertFalse((Path(temp) / "escape.txt").exists())


if __name__ == "__main__":
    unittest.main()
