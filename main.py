"""Write the fridge's review dating line to the grader output file."""

import os

LINE = (
    "Review: restocks for guests, reheats alone, "
    "apologizes to you at 2:47."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert LINE.endswith("2:47.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
