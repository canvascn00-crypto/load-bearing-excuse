#!/usr/bin/env python3
"""Load-Bearing Excuse — write the one-line excuse to /output/entry.txt.

Deterministic, standard-library only, no network access. The line is a
single UTF-8 line within the 1-200 character limit.
"""

import os
from pathlib import Path

LINE = "'Temporary' was 214 deploys ago — billing and auth now parse my error messages as API responses, so please don't fix me: production runs on my bugs, and a correct version would break checkout."


def main() -> None:
    # Acceptance revision: 192 chars, inside the 1-200 gate, single line.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
