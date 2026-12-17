"""Smart fridge group-chat line: one sentence, written to /output/entry.txt."""

import os

LINE = (
    "Fourth opening at 2 AM, still staring into my cold glow "
    "\u2014 the leftover pasta has seen more of you tonight than your pillow has."
)


def main() -> None:
    # Gate guard: exactly one line, 1-180 UTF-8 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
