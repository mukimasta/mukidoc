#!/usr/bin/env python3
"""Sync the root MUKIDOC_PROTOCOL.md into the initialization Skill's assets/.

The protocol in assets/ is only a copy and is not edited by hand. With --check, only check whether the copy matches the source; exit code 1 if it does not.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "MUKIDOC_PROTOCOL.md"
COPY = ROOT / "skills" / "mukidoc-init" / "assets" / "MUKIDOC_PROTOCOL.md"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check only, do not write")
    args = parser.parse_args()
    data = SOURCE.read_bytes()
    current = COPY.read_bytes() if COPY.exists() else None
    if current == data:
        print("The protocol in the Skill matches the source")
        return 0
    if args.check:
        print("The protocol in the Skill differs from the source; run scripts/sync_skill_assets.py to sync", file=sys.stderr)
        return 1
    COPY.parent.mkdir(parents=True, exist_ok=True)
    COPY.write_bytes(data)
    print(f"Synced: {COPY.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
