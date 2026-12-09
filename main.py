"""Late Again: one believable late excuse, reversal on the last beat."""

import os

LINE = (
    "Sorry — my bus came 12 minutes early for once, and I was "
    "still at home trusting it to be late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
