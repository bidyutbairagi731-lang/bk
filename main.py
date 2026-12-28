"""Write the one-line password excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry — I set it to my childhood dog's name plus our old house "
    "number, and now I can't remember which dog era I was in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
