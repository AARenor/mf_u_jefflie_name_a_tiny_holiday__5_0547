"""Write one short holiday line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "Day of the Wrong Chair: you sit in someone else's usual chair "
    "for one minute, then understand why it was theirs."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
