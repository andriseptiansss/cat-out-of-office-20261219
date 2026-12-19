#!/usr/bin/env python3
"""Cat's out-of-office auto-reply. Writes one line to /output/entry.txt."""

import os

LINE = (
    "She's in Bali till the 28th and I'm the cat covering her inbox. "
    "Urgent? Tell the neighbour in 4B, she feeds me at 6 sharp and still thinks I like her."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
