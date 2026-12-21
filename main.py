"""Santa apologizes at the door, with Dasher waiting on the roof."""

from pathlib import Path

ENTRY = "Sorry, Mrs. Alvarez — Dasher followed your porch light at 2:14, parked on the roof, and now he's asking for a receipt and a cookie."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
