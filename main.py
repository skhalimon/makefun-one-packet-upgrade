#!/usr/bin/env python3
# One packet upgrade entry: emit the noodle sentence for the harness.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "Temper a raw egg yolk with a ladle of the hot noodle broth and pour "
    "it back in, turning the soup into a glossy, silky sauce that clings "
    "to every strand."
)
MAX_CHARS = 180  # brief cap, verified before writing


def emit() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"too long: {len(LINE)}")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
