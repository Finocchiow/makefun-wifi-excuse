#!/usr/bin/env python3
"""Entry for: The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one line, in the router's own voice, to entry.txt.
The line was locked by team peer review: the apology format the
title asks for, one router-specific technical detail (the
neighbor's microwave screaming on the same channel), and a
physical punchline at the end (played dead). One line, 122
characters, under the 200-character cap.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I wasn't down: 47 devices were shouting and the "
    "neighbor's microwave was screaming on my channel, so I played dead."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= 200, f"entry must be at most 200 characters, got {len(LINE)}"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
