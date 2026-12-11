"""Funniest One-Line Excuse for Being Late — make.fun entry.

Choice and revision: Avoided traffic/alarm/cat entirely; the twist is being ready early, sitting down, and the couch legally adopting the speaker. Tightened to one beat with no explanation so it is repeatable.
Revision pass: cut every culprit except the couch so the adoption twist lands in one breath.
Gate: UTF-8 text, 1-200 characters, not only whitespace; one line. Entry is 102 characters.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late — I was ready early, got suspicious, sat down to wait, and my couch legally adopted me."
CAP = 200  # sealed gate cap, asserted before writing entry.txt


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= CAP, f"entry length {len(ENTRY)} exceeds gate cap {CAP}"
    assert chr(10) not in ENTRY, 'entry must be one line'
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
