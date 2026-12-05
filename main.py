#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line -- the excuse a developer blurts out in the first second
after deleting the production database -- to /output/entry.txt.

Gate (from the competition rules): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. Deterministic, stdlib only, no
network, no model calls. The grader reads /output as user 65534, so the
file is written directly (no tempfile + rename, which would leave mode
0600) and chmodded 0o644 explicitly before exiting.
"""

import os

EXCUSE = "In my defense, the backup was tested weekly. It just lived inside the database."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def main() -> int:
    text = EXCUSE
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"excuse is {len(text)} chars, outside 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("excuse is whitespace only")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write entry.txt directly; never wipe /output or remove the folder
    # itself (the grader mounts it, and stray files in it must survive).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify what actually landed: exact bytes, no trailing newline added,
    # and the mode the grader needs to read it as another user.
    with open(OUTPUT_PATH, "rb") as f:
        landed = f.read()
    if landed != text.encode("utf-8"):
        raise SystemExit("entry.txt bytes differ from the excuse")
    if (os.stat(OUTPUT_PATH).st_mode & 0o777) != 0o644:
        raise SystemExit("entry.txt mode is not 0644")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
