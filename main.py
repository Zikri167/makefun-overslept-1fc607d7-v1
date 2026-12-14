#!/usr/bin/env python3
"""Write the one-line oversleeping excuse to entry.txt.

Standard library only, deterministic, offline.
Output directory: MAKEFUN_OUTPUT_DIR wins over OUTPUT_DIR,
falling back to /output.
"""
import os

ENTRY = "My phone died, my watch died, and my rooster is a houseplant named Gerald."


def main():
    # Gate guard: one non-blank line of 1-120 characters, fail loudly
    # rather than write anything the scorer would refuse.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..120 or not one line")
    out_dir = (
        (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
        or (os.environ.get("OUTPUT_DIR") or "").strip()
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
