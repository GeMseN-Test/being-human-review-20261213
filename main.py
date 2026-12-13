"""Write one product review of being human.

The review is a single sentence of 21 words and 132 characters, inside
the 25-word and 180-character limits, closing with a four-star rating
that is part of the joke. It is written to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Being human: I booked eight hours of sleep, my bladder delivered "
    "four installments, so one star per completed delivery, no tip—★★★★☆"
)


def main() -> None:
    assert len(ENTRY) <= 180
    assert len(ENTRY.split()) <= 25
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
