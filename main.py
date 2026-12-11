#!/usr/bin/env python3
"""Write the one-line recipe entry for make.fun."""

import os
from pathlib import Path

# Three ingredients only: canned tomatoes, butter, and spaghetti.
LINE = (
    "Simmer canned tomatoes in butter 45 minutes until brick-red and jammy, "
    "then toss with spaghetti until glossy, silky, and restaurant-rich."
)


def main() -> None:
    assert LINE == LINE.strip()
    assert 1 <= len(LINE) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
