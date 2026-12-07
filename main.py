#!/usr/bin/env python3
# One original office-life joke in a single sentence:
import os

SENTENCE = "Our office printer only jams when the deadline is in five minutes, which is how I learned it has a better sense of timing than our project manager."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
