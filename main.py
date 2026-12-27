"""Smoke Detector Restaurant Review.

Writes a one-line (<=180 characters) restaurant review, from the
perspective of a kitchen smoke detector, to /output/entry.txt and
prints it to stdout.
"""

import os

ENTRY = "★☆☆☆☆ I screamed for six minutes while the chicken cremated, then the chef fanned me with a tea towel like I was the one who had ruined dinner."


def write_entry(entry, path="/output/entry.txt"):
    assert entry, "entry must not be empty"
    assert len(entry) <= 180, "entry must be at most 180 characters"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


def main():
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
