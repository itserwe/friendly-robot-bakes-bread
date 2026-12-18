"""Entry for make.fun bounty: One Image: A Friendly Robot Trying to Bake Bread.

Writes the finished 1024x1024 picture (entry.png, shipped in this repo)
to the grader's output directory as entry.png.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB grader limit


def validate_entry(path):
    """Fail loudly if entry.png is missing, not a PNG, or over 1 MiB."""
    if not os.path.isfile(path):
        sys.exit(f"error: entry image not found: {path}")
    size = os.path.getsize(path)
    if size == 0:
        sys.exit(f"error: entry image is empty: {path}")
    if size > MAX_BYTES:
        sys.exit(f"error: entry image is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as fh:
        header = fh.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        sys.exit(f"error: entry image is not a PNG (bad signature): {path}")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    validate_entry(src)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
