"""Emit one compact prediction for the 2030 one-liner bounty."""

from pathlib import Path

PREDICTION = (
    "In 2030, couples will fight over whose AI apologised first, "
    "because both sent 'sorry' at 7:03 a.m. and neither of them wrote it."
)


def main() -> None:
    # Keep the joke inside the gate even if it is tweaked later.
    assert 1 <= len(PREDICTION) <= 180
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
