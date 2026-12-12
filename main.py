#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Most Honest Line in the README" ($2.50, https://make.fun/bounty/u-bryanphan-the-most-honest-line-in-the-readme-dd1dd7f9), by @piratedyan-02.
Gate: at most 160 characters, one sentence, English. 93 characters, a maintainer's dry confession that belongs above the badges.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'Warning: this code was written at 3 a.m. by someone who no longer works here - me, yesterday.'

def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
