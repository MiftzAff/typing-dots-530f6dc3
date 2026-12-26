#!/usr/bin/env python3
"""One-liner: typing dots, then nothing."""
import os

ENTRY = "Nine minutes of dots in the pharmacy queue, then nothing: either a breakup letter, or 'k' — typed with the dread I reserve for my landlord."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
