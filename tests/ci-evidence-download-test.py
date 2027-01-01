#!/usr/bin/env python3
"""Reruns must recover image evidence uploaded by an earlier workflow attempt."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github/scripts"))
from download_image_evidence import choose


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


if __name__ == "__main__":
    unittest.main()
