# SPDX-License-Identifier: MIT
"""Cron Job Confessions entry: one 140-character excuse."""

import os

LINE = (
    "Sorry — monthly sounded lonely, so I set * * * * *; "
    "43,199 runs later, your inbox has a restraining order against my enthusiasm."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
