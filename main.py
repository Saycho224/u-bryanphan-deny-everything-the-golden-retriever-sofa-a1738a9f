"""Nothing Happened Here.

Editorial cartoon entry: a golden retriever sits proudly in the
middle of an exploded sofa cushion, white fluff everywhere, wearing
the calm of a dog who is certain nothing happened.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "9e2fc61fb1b92006f84d8653a84d847dbf723c7b31401d63d343b0b5b709df92"
TITLE = "Nothing Happened Here"


def source_image():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.png")
    return os.path.join(os.sep, "output", "entry.png")


def digest_of(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def main():
    source = source_image()
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    actual = digest_of(source)
    assert actual == EXPECTED_SHA256, f"entry.png sha256 mismatch: {actual}"
    with open(source, "rb") as handle:
        signature = handle.read(8)
    assert signature == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert os.path.getsize(source) <= 1048576, "entry.png exceeds 1 MiB gate"
    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    written = digest_of(destination)
    assert written == EXPECTED_SHA256, f"output sha256 mismatch: {written}"
    print(f"{TITLE}: wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
