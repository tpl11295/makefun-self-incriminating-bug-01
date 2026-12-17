#!/usr/bin/env python3
# Self-Incriminating Bug Lines: The Long Comedy Jam —
# the reporter tried to wake the router with coffee, deadpan,
# not a blame-the-app line; the twist lands on the last four words.
# Gate check: 60 characters, under the 200 cap; one line, no newline.
import os

LINE = "Wi-Fi died after I poured coffee on the router to wake it up"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
assert "\n" not in LINE, "entry must be one line"
assert "coffee" in LINE and "wake it up" in LINE, "entry must keep its coffee-to-wake-it-up twist"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
