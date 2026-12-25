#!/usr/bin/env python3
"""Decode the entry picture.

The entry for the make.fun bounty "The Cat Clearly Did Not Knock Over
That Mug" is a single square picture (1024x1024 PNG) of a house cat
sitting calmly beside a freshly knocked-over coffee mug, acting
completely innocent. It was generated with Nano Banana (Gemini image
generation) and is stored base64-encoded in cat.png.b64 so the whole
entry is plain text. Running this program writes cat.png next to it.
"""

import base64
import os
import hashlib
import pathlib
import sys

EXPECTED_SHA256 = "2f095b26f6a2944d7711f0812c2b85bdd71f1f83d6da5766d7613de615e52cdc"


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    encoded = (here / "cat.png.b64").read_text(encoding="ascii")
    picture = base64.b64decode(encoded)
    digest = hashlib.sha256(picture).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"checksum mismatch: {digest}", file=sys.stderr)
        return 1
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", str(here)))
    out = out_dir / "cat.png"
    out.write_bytes(picture)
    print(f"wrote {out} ({len(picture)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
