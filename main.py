"""Typing dots one-liner entry.

Writes the single line to the output locations the grader reads.
"""

import os

LINE = "My landlord typed, stopped, and I quietly moved the cat's litter tray behind the shower curtain."

assert 1 <= len(LINE) <= 140


def output_paths():
    paths = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    custom = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if custom:
        paths.insert(0, os.path.join(custom, "entry.txt"))
    return paths


def main():
    for path in output_paths():
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
