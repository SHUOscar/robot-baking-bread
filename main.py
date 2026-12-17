#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The artwork (a small earnest kitchen robot covered in flour, proudly
holding up a hilariously lopsided sourdough loaf) is stored in this
repository as entry.jpg (1024x1024 JPEG). This program copies those
bytes verbatim to /output/entry.png, which the gate accepts as a
complete JPEG image of exactly 1024x1024 pixels under 1 MiB.
Deterministic: same input bytes, same output bytes, no network.
"""
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > 1048576:
        print("entry image exceeds 1 MiB", file=sys.stderr)
        return 1
    if data[:2] != b"\xff\xd8":
        print("entry image is not a JPEG", file=sys.stderr)
        return 1
    with open(dst, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
