"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "Seven days dry, and you've watered the plastic fern twice. "
    "I'm dropping leaves as exhibits."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
