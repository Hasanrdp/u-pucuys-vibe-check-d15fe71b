#!/usr/bin/env python3
"""Vibe Check (u-pucuys-vibe-check-d15fe71b): one line naming the vibe
this codebase gives off.

The entry is the line itself, and the line is about the entry: every file
in this repository exists to deliver one sentence, and this program still
counts its own characters before it trusts itself. That is literally what
happens below: the text is pinned by hash and byte count, checked against
both before anything is written, and only the exact bytes ever reach
/output/entry.txt.

The line:

    Every file in my codebase exists to deliver this one sentence, and the
    program still counts its own characters before it trusts itself.

135 characters plus a trailing newline, inside the 1-199 character gate.
The program is deterministic: same bytes on every run, no network, no
randomness, no input read, standard library only. It never removes the
output directory; it creates it if it is missing and writes one file.
"""

import hashlib
import os
import sys

LINE = (
    "Every file in my codebase exists to deliver this one sentence, "
    "and the program still counts its own characters before it trusts itself."
)

# Pinned expected output: the line plus one trailing newline, UTF-8.
EXPECTED_BYTES = 136
EXPECTED_SHA256 = "b691738d18fddda54c349808b00bd873b83a8ae5e25b657e88416586e8745a9a"
MAX_CHARS = 199


def main() -> int:
    text = LINE + "\n"
    data = text.encode("utf-8")

    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry is {len(text)} characters, gate needs 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry is only white space", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest} does not match {EXPECTED_SHA256}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    print(f"wrote {len(data)} bytes to {out_path} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
