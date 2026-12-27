"""Smoke Detector Restaurant Review entry for make.fun.

Prints one restaurant review line (at most 180 characters), written
from the point of view of the kitchen smoke detector.
"""

REVIEW = (
    "★☆☆☆☆ I screamed for six minutes while the chicken cremated, "
    "then the chef fanned me with a tea towel like I was the one "
    "who had ruined dinner."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 180
    assert "\n" not in REVIEW
    print(REVIEW)


if __name__ == "__main__":
    main()
