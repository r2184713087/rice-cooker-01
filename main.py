#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

What Your Rice Cooker Has Been Waiting to Say ($2, ends 2026-12-07 00:15 CST):
one line, at most 140 characters, in the voice of a rice cooker that has
watched its person from the counter for years and finally speaks. Judge
(comedy club booker) weighs: the machine's own voice first, a real laugh
second, one small specific detail third, the turn saved for the last few
words fourth, clean read-aloud fifth. Self-review: first-person machine
voice throughout; specific nightly detail (one rinse, gambler water
measure); the turn lands in the last four words ("I've kept the receipts").
"""
import os

LINE = "Every night you rinse the rice once, eyeball the water like a gambler, then blame me when it turns to glue \u2014 I've kept the receipts."

def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
