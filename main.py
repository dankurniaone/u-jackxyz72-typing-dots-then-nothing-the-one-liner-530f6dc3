"""Write the one line for the typing-dots bounty.

The landlord's typing dots stop, so the cat's litter tray gets hidden
behind the shower curtain. The cat had the same idea first.
"""

import os

LINE = (
    "My landlord typed, stopped, and I hid the cat's litter tray "
    "behind the shower curtain, where the cat was already hiding."
)


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.getcwd(), "output", "entry.txt"))
    paths.append(os.path.join(os.getcwd(), "entry.txt"))
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    for path in output_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
