"""Write the one-line alarm clock review to the output file."""

from pathlib import Path

REVIEW = (
    "It glows all night like it's plotting, evicts me from sleep at 6:30, "
    "then rents it back nine snoozed minutes at a time."
)


def main() -> None:
    if "\n" in REVIEW or not 1 <= len(REVIEW) <= 140 or not REVIEW.strip():
        raise ValueError("review must be one line of 1-140 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
