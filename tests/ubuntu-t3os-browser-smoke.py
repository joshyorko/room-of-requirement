#!/usr/bin/env python3
"""Open two isolated T3OS spaces and screenshot each private display."""

from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

SOCK = "/tmp/t3os-spaces/ctl.sock"
ARTIFACTS = Path(os.environ.get("ROR_T3OS_ARTIFACTS", "/tmp/ubuntu-t3os-artifacts"))


def request(conn: socket.socket, payload: dict) -> dict:
    conn.sendall((json.dumps(payload) + "\n").encode())
    line = conn.makefile().readline()
    if not line:
        raise RuntimeError("space daemon closed the connection")
    reply = json.loads(line)
    if "error" in reply:
        raise RuntimeError(reply["error"])
    return reply


def connect() -> socket.socket:
    conn = socket.socket(socket.AF_UNIX)
    conn.connect(SOCK)
    return conn


def wait_socket(display: str, timeout: float = 20) -> None:
    path = Path(f"/tmp/.X11-unix/X{display.lstrip(':')}")
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if path.exists():
            return
        time.sleep(0.1)
    raise RuntimeError(f"display {display} did not appear")


def open_page(display: str, profile: Path, title: str, color: str) -> subprocess.Popen:
    profile.mkdir(parents=True, exist_ok=True)
    html = profile / "index.html"
    html.write_text(
        f"<!doctype html><title>{title}</title>"
        f"<body style='background:{color};color:white;font:48px sans-serif'>"
        f"<h1>{title}</h1><p>{display}</p></body>"
    )
    env = os.environ.copy()
    env["DISPLAY"] = display
    return subprocess.Popen(
        [
            "google-chrome",
            f"--user-data-dir={profile}",
            "--no-first-run",
            "--no-default-browser-check",
            "--password-store=basic",
            "--ozone-platform=x11",
            "--disable-gpu",
            f"--class={title}",
            html.as_uri(),
        ],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def screenshot(display: str, dest: Path) -> None:
    env = os.environ.copy()
    env["DISPLAY"] = display
    subprocess.run(
        ["import", "-window", "root", str(dest)],
        env=env,
        check=True,
        timeout=20,
    )
    if dest.stat().st_size < 1000:
        raise RuntimeError(f"screenshot {dest} is too small")


def main() -> int:
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    first = connect()
    second = connect()
    browsers: list[subprocess.Popen] = []
    try:
        a = request(first, {"op": "create", "label": "smoke-a", "key": "smoke-session-a"})
        b = request(second, {"op": "create", "label": "smoke-b", "key": "smoke-session-b"})
        if a["display"] == b["display"] or a["n"] == b["n"]:
            raise RuntimeError(f"spaces are not isolated: {a} {b}")
        wait_socket(a["display"])
        wait_socket(b["display"])
        profile_a = Path.home() / ".cache/t3os/spaces" / str(a["n"]) / "chrome"
        profile_b = Path.home() / ".cache/t3os/spaces" / str(b["n"]) / "chrome"
        if profile_a == profile_b:
            raise RuntimeError("browser profiles are not separate")
        browsers.append(open_page(a["display"], profile_a, "session-a", "#1d4ed8"))
        browsers.append(open_page(b["display"], profile_b, "session-b", "#b45309"))
        time.sleep(4)
        shot_a = ARTIFACTS / "session-a.png"
        shot_b = ARTIFACTS / "session-b.png"
        screenshot(a["display"], shot_a)
        screenshot(b["display"], shot_b)
        report = {
            "space_a": a,
            "space_b": b,
            "profile_a": str(profile_a),
            "profile_b": str(profile_b),
            "screenshot_a": str(shot_a),
            "screenshot_b": str(shot_b),
        }
        (ARTIFACTS / "browser-sessions.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps(report, indent=2))
        print("PASS: two concurrent isolated browser/display sessions")
        return 0
    finally:
        for proc in browsers:
            proc.terminate()
        first.close()
        second.close()


if __name__ == "__main__":
    sys.exit(main())
