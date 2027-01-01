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


def x_server_id(display: str) -> dict:
    env = os.environ.copy()
    env["DISPLAY"] = display
    info = subprocess.check_output(["xdpyinfo"], env=env, text=True, timeout=10)
    socket_path = Path(f"/tmp/.X11-unix/X{display.lstrip(':')}")
    stat = socket_path.stat()
    vendor = next(line.split(":", 1)[1].strip() for line in info.splitlines() if line.startswith("vendor string:"))
    name = next(line.split(":", 1)[1].strip() for line in info.splitlines() if line.startswith("name of display:"))
    return {
        "display": display,
        "name": name,
        "vendor": vendor,
        "socket": str(socket_path),
        "inode": stat.st_ino,
        "device": stat.st_dev,
    }


def serve_probe() -> tuple[subprocess.Popen, int]:
    launcher = r'''
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/set"):
            body = b"""<!doctype html><title>set</title><script>
document.cookie = "t3os_session=alpha-secret; path=/";
localStorage.setItem("t3os_session", "alpha-secret");
document.body.textContent = document.cookie + " " + localStorage.getItem("t3os_session");
</script>"""
        else:
            body = b"""<!doctype html><title>read</title><script>
document.body.textContent = "cookie=" + document.cookie + " storage=" + localStorage.getItem("t3os_session");
</script>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *_args):
        return
httpd = ThreadingHTTPServer(("127.0.0.1", 0), H)
print(httpd.server_address[1], flush=True)
httpd.serve_forever()
'''
    proc = subprocess.Popen([sys.executable, "-c", launcher], stdout=subprocess.PIPE, text=True)
    assert proc.stdout is not None
    port = int(proc.stdout.readline().strip())
    return proc, port


def chrome(display: str, profile: Path, url: str, title: str) -> subprocess.Popen:
    profile.mkdir(parents=True, exist_ok=True)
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
            url,
        ],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def profile_contains(profile: Path, secret: str) -> bool:
    needle = secret.encode()
    if not profile.exists():
        return False
    for path in profile.rglob("*"):
        if path.is_file() and needle in path.read_bytes():
            return True
    return False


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
        x_a = x_server_id(a["display"])
        x_b = x_server_id(b["display"])
        if x_a["inode"] == x_b["inode"] or x_a["name"] == x_b["name"]:
            raise RuntimeError(f"displays are not distinct X servers: {x_a} {x_b}")
        server, port = serve_probe()
        browsers.append(server)
        probe_a = chrome(a["display"], profile_a, f"http://127.0.0.1:{port}/set", "session-a")
        probe_b = chrome(b["display"], profile_b, f"http://127.0.0.1:{port}/read", "session-b")
        browsers.extend((probe_a, probe_b))
        time.sleep(4)
        probe_a.terminate()
        probe_b.terminate()
        probe_a.wait(timeout=10)
        probe_b.wait(timeout=10)
        browsers.append(open_page(a["display"], profile_a, "session-a", "#1d4ed8"))
        browsers.append(open_page(b["display"], profile_b, "session-b", "#b45309"))
        time.sleep(3)
        shot_a = ARTIFACTS / "session-a.png"
        shot_b = ARTIFACTS / "session-b.png"
        screenshot(a["display"], shot_a)
        screenshot(b["display"], shot_b)
        # Chrome keeps profile files locked while it runs. Stop the browsers, then
        # require the secret in session A's profile and nowhere in session B's.
        for proc in browsers:
            if proc is not server:
                proc.terminate()
        time.sleep(1)
        if not profile_contains(profile_a, "alpha-secret"):
            raise RuntimeError("session A profile did not store its cookie or localStorage value")
        if profile_contains(profile_b, "alpha-secret"):
            raise RuntimeError("session B profile contains session A's cookie or localStorage value")
        report = {
            "space_a": a,
            "space_b": b,
            "profile_a": str(profile_a),
            "profile_b": str(profile_b),
            "x_a": x_a,
            "x_b": x_b,
            "isolated_secret": "alpha-secret",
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
