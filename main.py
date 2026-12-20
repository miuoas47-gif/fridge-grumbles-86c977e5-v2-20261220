#!/usr/bin/env python3
"""Write the fridge's 2 AM complaint to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Close the door: it's 2 AM, you're barefoot again, eating shredded "
    "cheese from the bag while my pickles pretend not to know you."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
