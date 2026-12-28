#!/usr/bin/env python3
"""Floury Robot Sourdough entry program (Python 3.13, standard library only).

The artwork in entry.png beside this file was drawn procedurally during the
build session: a tiny flour-dusted kitchen robot in a tilted chef hat proudly
presents a hilariously lopsided sourdough loaf on a tray ("TA-DA!"), in a
warm kitchen with a flour sack, mixing bowl and floury footprints.

The grading image holds only the standard library, so this program ships the
finished 1024x1024 PNG in the repository and copies it to /output/entry.png,
verifying the PNG header and dimensions on the way out.
"""

import os
import shutil
import struct
import sys

EXPECTED = (1024, 1024)
MAX_BYTES = 1024 * 1024


def png_size(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1
    size = png_size(source)
    if size != EXPECTED:
        print(f"artwork is {size[0]}x{size[1]}, expected 1024x1024",
              file=sys.stderr)
        return 1
    nbytes = os.path.getsize(source)
    if nbytes > MAX_BYTES:
        print(f"artwork is {nbytes} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else here
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if os.path.abspath(dest) != os.path.abspath(source):
        shutil.copyfile(source, dest)
    print(f"wrote {dest} {size[0]}x{size[1]} {nbytes} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
