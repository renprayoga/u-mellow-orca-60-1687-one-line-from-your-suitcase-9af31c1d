"""Write one deadpan line from a suitcase after the trip."""

import os

LINE = (
    "You sat on me to zip shoes you never wore, then left me "
    "by the door for a week with a damp swimsuit inside."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
