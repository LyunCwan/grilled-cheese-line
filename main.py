"""One-line grilled cheese recipe, one sentence, <=200 chars."""

import os

LINE = (
    "Mayo thick sourdough outside and dust with grated Parmesan, fill with "
    "sharp cheddar and mozzarella, grill on low under a lid 3 minutes a side, "
    "rest 1 minute, then pull."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
