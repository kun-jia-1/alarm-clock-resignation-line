#!/usr/bin/env python3
"""make.fun entry: Your Alarm Clock's Resignation Letter, In One Line.

Writes the one-line entry to /output/entry.txt and prints it.
"""
import os

ENTRY = "Dear Owner, after years of being snoozed, slammed, and blamed for your Mondays, I resign — effective immediately, and no, I won't wake you for my farewell party."

def main():
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            continue
    print(ENTRY)

if __name__ == "__main__":
    main()
