"""Wallet Yelp review entry: one line, written to /output/entry.txt."""

import os

REVIEW = (
    "★☆☆☆☆ I'm his wallet, he's my worst guest: checks in one $20, "
    "checks out $340 for a 'rare' keyboard, leaves me holding the "
    "$14.99 cloud-storage bill he calls 'the attic.' Still, I fold."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
