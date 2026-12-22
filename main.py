#!/usr/bin/env python3
"""Night-shift cat cashier: writes the entry picture to /output/entry.png.

The artwork (entry.png, shipped beside this file) shows a small, very
sleepy orange tabby in a teal store uniform and cap, working the 3 a.m.
shift alone: one paw on the barcode scanner, cheek propped on the other,
coffee steaming beside the till, snack shelves and a drinks fridge behind,
a wall clock at three and a crescent moon in the window.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
EXPECTED = (1024, 1024)


def png_dimensions(path):
    """Return (width, height) read from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def check_source(path):
    """Fail loudly before copying if the shipped artwork breaks the gate."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f"missing artwork: {path}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"artwork is {size} bytes, over the 1 MiB cap")
    dims = png_dimensions(path)
    if dims != EXPECTED:
        raise ValueError(f"artwork is {dims[0]}x{dims[1]}, expected 1024x1024")
    return size


def output_path():
    """The grader reads /output/entry.png; fall back to ./output locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "output", "entry.png")


def main():
    size = check_source(SOURCE)
    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(SOURCE, destination)
    written = os.path.getsize(destination)
    if written != size:
        raise IOError(f"copied {written} bytes, expected {size}")
    print(f"wrote {destination} ({written} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
