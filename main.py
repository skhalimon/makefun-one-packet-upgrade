#!/usr/bin/env python3
"""Write the One Packet, One Genius Upgrade entry to entry.txt."""
import os, sys
from pathlib import Path
ENTRY = 'Temper a raw egg yolk with a ladle of the hot noodle broth and pour it back in, turning the soup into a glossy, silky sauce that clings to every strand.' + "\n"
def main():
    assert len(ENTRY.strip()) <= 180, len(ENTRY.strip())
    assert "\n" not in ENTRY.strip()
    out = Path(sys.argv[1]) if len(sys.argv)>1 else Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out/"entry.txt").write_text(ENTRY, encoding="utf-8")
if __name__ == "__main__":
    main()
