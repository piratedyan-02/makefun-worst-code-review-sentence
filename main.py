#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Worst Sentence in a Code Review"
($2, https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Judge brief, in order: really one such sentence, the worst thing to hear in a code review; funnier wins; specific about real code review work (a diff, a pull request, a variable name, a failed test); sounds like something a person would actually say; fresh angle, not a stock complaint.
"""

import os
from pathlib import Path

LINE = (
    'LGTM — I didn’t read it, but the tests pass, and the tests were written by the same person who wrote the bug.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
