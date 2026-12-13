"""Write the one-line human review entry."""

import os
import sys
from pathlib import Path

REVIEW = (
    "Being human is five stars minus one each for stair knees, "
    "sleeping wrong, cheek-biting teeth and 3am bladder, leaving one star."
)


def check_review(text):
    words = text.split()
    if not 1 <= len(text) <= 180:
        raise ValueError("review must be 1 to 180 characters")
    if len(words) > 25:
        raise ValueError("review must be at most 25 words")
    if text.count(".") != 1 or not text.endswith("one star."):
        raise ValueError("review must be one sentence ending in its star rating")
    if "\n" in text or "!" in text or "?" in text:
        raise ValueError("review must stay on one line")
    return text


def output_folder():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(check_review(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
