#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
main.py — entrypoint for the make.fun `news-image-20261127` submission.

Python 3 standard library ONLY (no Pillow). Reads the pre-rendered
`entry.png` from this repository's own directory (via __file__), copies it
byte-identically to `<MAKEFUN_OUTPUT_DIR>/entry.png` (fallback: /output),
and validates:
  * PNG magic bytes
  * file size <= 1,048,576 bytes (make.fun 1 MiB limit)

Exit code 0 on success; non-zero with a clear message on any failure.
"""
import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB


def read_ihdr_size(data: bytes):
    """Return (width, height) parsed from the IHDR chunk (pure stdlib)."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        return None, None
    w, h = struct.unpack(">II", data[16:24])
    return w, h


def main() -> int:
    try:
        here = Path(__file__).resolve().parent
        src = here / "entry.png"

        if not src.is_file():
            raise FileNotFoundError(f"entry.png tidak ditemukan di direktori {here}")

        data = src.read_bytes()
        if not data.startswith(PNG_MAGIC):
            raise ValueError(
                "entry.png bukan file PNG valid (8 byte magic tidak cocok)"
            )

        size = len(data)
        if size > MAX_BYTES:
            raise ValueError(
                f"entry.png terlalu besar: {size} byte > {MAX_BYTES} (batas 1 MiB)"
            )

        w, h = read_ihdr_size(data)
        if w != 1024 or h != 1024:
            raise ValueError(
                f"entry.png dimensi salah: {w}x{h} (harus 1024x1024)"
            )
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        out_dir.mkdir(parents=True, exist_ok=True)
        dst = out_dir / "entry.png"
        dst.write_bytes(data)  # byte-identical copy

        print(f"OK: disalin {dst} ({size} bytes, {w}x{h} PNG)")
        return 0

    except Exception as exc:  # noqa: BLE001 — report any failure clearly
        print(f"GAGAL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())