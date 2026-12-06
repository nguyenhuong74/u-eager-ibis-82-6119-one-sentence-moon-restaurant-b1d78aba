#!/usr/bin/env python3
"""Write a one-sentence review of the Moon as a restaurant."""

import os
from pathlib import Path

REVIEW = (
    "Book the Earthrise table, order the scallops rehydrated tableside, "
    "and enjoy service so unpretentious the maître d' never asked whether "
    "we had a reservation, there being no walk-ins on the Moon."
)


def validate(text: str) -> None:
    if not text.strip() or text != text.strip():
        raise ValueError("review must not be blank or padded with whitespace")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"review is {len(text)} characters, over the 240 limit")
    if not text.endswith("."):
        raise ValueError("review must end with a full stop")
    body = text[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("review must be a single sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("review must fit on one line")


def main() -> None:
    validate(REVIEW)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
