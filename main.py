#!/usr/bin/env python3
"""Write the one-line search-history confession entry."""

import os

ENTRY = (
    "I'm her search history: 19 searches this week for 'baby names that "
    "mean brave', and she hasn't told anyone yet that she's pregnant."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
