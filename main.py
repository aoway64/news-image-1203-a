# News-image entry for 3 December 2026 (Python 3.13, standard library only).
#
# The picture lives in this repository as entry.png; this program places
# those exact bytes at /output/entry.png so the judge sees the picture
# itself. It uses no network and writes nothing else.
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1_048_576  # the gate refuses a picture past 1 MiB

size = os.path.getsize(SOURCE)
if size > MAX_BYTES:
    print(f"entry.png is {size} bytes, over the 1 MiB gate limit", file=sys.stderr)
    sys.exit(1)

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SOURCE, TARGET)
copied = os.path.getsize(TARGET)
if copied != size:
    print(f"copy mismatch: {TARGET} is {copied} bytes, expected {size}", file=sys.stderr)
    sys.exit(1)
print(f"wrote {TARGET} ({size} bytes)")
