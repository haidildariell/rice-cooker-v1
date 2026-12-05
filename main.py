"""Rice cooker entry: what it has been waiting to say.

Builds the single-line entry from named parts, validates it,
then writes it to /output/entry.txt. Stdlib only, deterministic.
"""

import hashlib
import os

ENTRY_PARTS = {
    "opener": "You left the rice paddle inside me overnight.",
    "aside": "Cute.",
    "punchline": "First commitment you've kept since 2019.",
}

EXPECTED_LENGTH = 92
EXPECTED_MD5 = "0650d10b4b22cd334cf7a2dca8fdb2a9"

PART_ORDER = ("opener", "aside", "punchline")


def digest_of(text):
    """MD5 hex digest of the entry text."""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def assemble(parts):
    """Join the named parts in PART_ORDER into the final one-line entry."""
    return " ".join(parts[key] for key in PART_ORDER)


def check_entry(text):
    """Small validation helper: one line, exact length, exact digest."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(f"entry length {len(text)} != {EXPECTED_LENGTH}")
    if digest_of(text) != EXPECTED_MD5:
        raise ValueError(f"entry md5 {digest_of(text)} != {EXPECTED_MD5}")
    return True


def main():
    text = assemble(ENTRY_PARTS)
    check_entry(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
