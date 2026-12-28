#!/usr/bin/env python3
"""Write the one-line Monday excuse for the alarm-clock bounty.

The joke is built like a text you would really send: a small, specific
morning disaster (the 6 a.m. alarm, the hidden keys, the coffee on the
shirt) that keeps escalating because every object in it has quit on the
sender at once, until the sender is the only one who showed up.  One
line, inside the 160-character gate, written unchanged on every run --
no network, no clock, no randomness -- so both grader runs agree byte
for byte.
"""

import os

LINE = (
    "Sorry I'm late: my 6 a.m. alarm quit on Monday, hid my keys as "
    "severance, and my coffee resigned onto my shirt -- I'm the only "
    "one who showed up."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
