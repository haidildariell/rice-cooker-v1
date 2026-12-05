#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single chosen line, in the rice cooker's own voice, to
/output/entry.txt. Standard library only, fully deterministic: the same
text is written on every run.
"""

import os

ENTRY = "You left the rice paddle inside me overnight. Cute. First commitment you've kept since 2019."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
