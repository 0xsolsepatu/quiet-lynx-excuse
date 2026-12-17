"""Write the single-line excuse entry to /output/entry.txt."""

import os

LINE = "My train was on time this morning, which caught me completely unprepared."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
