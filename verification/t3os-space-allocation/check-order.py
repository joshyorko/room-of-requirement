#!/usr/bin/env python3
"""Fail if destroy() returns a space number before its X server is stopped."""

from pathlib import Path
import sys

SOURCE = Path(__file__).resolve().parents[2] / (
    "src/ubuntu-t3os/vendor/t3os/root/usr/local/bin/t3os-space"
)


def destroy_body(text: str) -> str:
    start = text.index("    def destroy(self, n: int) -> None:")
    end = text.index("\n    def ", start + 1)
    return text[start:end]


def main() -> int:
    body = destroy_body(SOURCE.read_text())
    stop = body.find('systemctl", "--user", "stop"')
    freed = body.find("self.free[n] = None")
    socket = body.find("os.remove(x_socket(n))")
    if min(stop, freed, socket) < 0:
        print("destroy() no longer stops the slice, removes the socket, and frees n")
        return 1
    if not (stop < socket < freed):
        print("destroy() frees the space number before the X server is stopped")
        print(body)
        return 1
    print("PASS: destroy() stops the X server before returning the space number")
    return 0


if __name__ == "__main__":
    sys.exit(main())
