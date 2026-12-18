#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat (u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3).

The entry text is fixed: no network, no randomness, every run writes the
same bytes so both graded runs match exactly.
"""
import pathlib

LINE = (
'''
My alarm clock snoozes itself, blames daylight saving, and wakes the cat only to complain about the cat's sleeping habits.
'''
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
