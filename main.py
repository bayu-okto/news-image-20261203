#!/usr/bin/env python3
"""Entry program for make.fun "Sum up 3 December's world news in one image".

The front page itself (entry.png, 1024x1024) is rendered from render.py in
this repository, so this program's only job is to place that exact file into
the output directory. Copying instead of re-rendering keeps both grader runs
byte-identical, which is what the bounty requires.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Gate limits checked on stderr (the gate itself refuses a picture past them,
not this program, which copies it either way):
  * PNG or JPEG by its first bytes, named entry.png either way
  * at most 1 MiB (1048576 bytes)
  * at most 1024 by 1024 pixels
  * a whole PNG: every chunk present with a valid CRC
"""

import os
import shutil
import struct
import sys
import zlib

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SOI = b"\xff\xd8\xff"


def picture_problems(path):
    """Each gate limit the picture at `path` is past, one line each."""
    problems = []
    try:
        size = os.path.getsize(path)
    except OSError as exc:
        return [f"picture: cannot read {path}: {exc}"]
    with open(path, "rb") as handle:
        head = handle.read(33)
    name = os.path.basename(path)
    if size > MAX_BYTES:
        problems.append(
            f"picture cap: {name} is {size:,} bytes (max {MAX_BYTES:,})")
    dims = picture_size(path, head)
    if dims is None:
        problems.append(
            f"picture: {name} is neither a PNG nor a JPEG whose size can "
            "be read (by its first bytes, whatever its name says)")
    else:
        width, height = dims
        if width > MAX_WIDTH or height > MAX_HEIGHT:
            problems.append(
                f"picture cap: {name} is {width}x{height} pixels "
                f"(max {MAX_WIDTH}x{MAX_HEIGHT})")
        elif width < 1 or height < 1:
            problems.append(
                f"picture cap: {name} is {width}x{height} pixels (min 1x1)")
    if head.startswith(PNG_SIGNATURE):
        problems.extend(png_problems(path))
    return problems


def picture_size(path, head):
    """A PNG's or a JPEG's (width, height) from its first bytes, else None."""
    if head.startswith(PNG_SIGNATURE) and len(head) >= 24:
        if head[12:16] == b"IHDR":
            width, height = struct.unpack(">II", head[16:24])
            return width, height
        return None
    if not head.startswith(JPEG_SOI):
        return None
    # A JPEG: walk its segments to the first frame header (SOF0-SOF15,
    # except DHT, JPG and DAC).
    with open(path, "rb") as handle:
        data = handle.read(1 << 20)
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = (data[at + 5] << 8) | data[at + 6]
            width = (data[at + 7] << 8) | data[at + 8]
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + ((data[at + 2] << 8) | data[at + 3])
    return None


def png_problems(path):
    """Chunk-level problems of a PNG: truncated file or a bad CRC."""
    problems = []
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        return ["picture: not a PNG file"]
    at = 8
    seen_iend = False
    while at + 8 <= len(data):
        length = struct.unpack(">I", data[at:at + 4])[0]
        kind = data[at + 4:at + 8]
        if at + 12 + length > len(data):
            problems.append(
                f"picture: PNG chunk {kind.decode('latin-1')} is truncated")
            return problems
        stored_crc = struct.unpack(">I", data[at + 8 + length:at + 12 + length])[0]
        actual_crc = zlib.crc32(data[at + 4:at + 8 + length]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            problems.append(
                f"picture: PNG chunk {kind.decode('latin-1')} has a bad CRC")
        at += 12 + length
        if kind == b"IEND":
            seen_iend = True
            break
    if not seen_iend:
        problems.append("picture: PNG has no IEND chunk")
    elif at != len(data):
        problems.append("picture: trailing bytes after the PNG IEND chunk")
    return problems


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(output_dir, "entry.png")
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    dims = picture_size(target, open(target, "rb").read(33))
    print(f"news-image-20261203: copied entry.png "
          f"({size:,} bytes, {dims[0]}x{dims[1]}) to {target}")
    problems = picture_problems(target)
    if problems:
        print("news-image-20261203: the gate refuses it:", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
