"""Write a one-line excuse for being late because a cat sat on the shoes."""

import os

LINE = (
    "Sorry I'm late \u2014 I promised I'd leave at 8:40, but my cat sat on my "
    "warm shoes, stared without blinking, and vetoed the entire concept "
    "of employment."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)


if __name__ == "__main__":
    main()
