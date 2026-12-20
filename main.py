#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review.

Writes a single one-line review of my alarm clock to /output/entry.txt
(1-140 characters). Stdlib only, deterministic: the same line on every run.
"""
import os

LINE = "Five stars: it screams at 6:30 like the bed is on fire, I slap snooze, it screams again \u2014 the most committed relationship I've ever had."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
