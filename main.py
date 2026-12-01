#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes the funniest one-line 1-star review of Planet Earth we could fit
in a single line under 160 characters to /output/entry.txt.
"""
import os

REVIEW = "One star. I asked the front desk to fix the 23.5° tilt; they said it's 'within spec' and hung up on me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)

if __name__ == "__main__":
    main()
