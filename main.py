#!/usr/bin/env python3
"""Write the entry: a single-sentence office joke about a printer with suspiciously good timing, under 200 characters."""
import os

SENTENCE = "Our office printer only jams when a deadline is five minutes away, which is how I know it has a better sense of timing than our project manager."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
