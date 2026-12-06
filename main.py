#!/usr/bin/env python3
"""Entrypoint for news-image-20261206 (THE SUNDAY GLOBE).

Writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output, else ./out).
The image is produced by render.py (Pillow, deterministic: fixed fonts,
no randomness, no network). If Pillow is unavailable in the sandbox,
the pre-rendered entry.png shipped in this repository is copied instead,
so the output is byte-identical either way.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def _is_png(path):
    try:
        with open(path, "rb") as fh:
            return fh.read(8) == PNG_MAGIC
    except OSError:
        return False


def _report(path):
    with open(path, "rb") as fh:
        data = fh.read()
    print("wrote %s (%d bytes, sha256 %s)"
          % (path, len(data), hashlib.sha256(data).hexdigest()))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    bundled = os.path.join(HERE, "entry.png")
    rendered = False
    try:
        sys.path.insert(0, HERE)
        import render
        render.build(target)
        rendered = _is_png(target)
        if not rendered:
            print("render produced an invalid PNG, using bundled copy",
                  file=sys.stderr)
    except Exception as exc:  # noqa: BLE001 - sandbox fallback must not fail
        print("render failed (%s), using bundled copy" % exc, file=sys.stderr)
    if not rendered:
        if not os.path.exists(bundled):
            raise RuntimeError("no render and no bundled entry.png")
        shutil.copyfile(bundled, target)
    _report(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
