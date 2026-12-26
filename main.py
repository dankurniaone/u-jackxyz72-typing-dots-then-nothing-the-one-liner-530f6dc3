import os
from pathlib import Path

LINE = "My landlord typed, stopped, and I hid the cat's litter tray behind the shower curtain."


def output_destinations() -> list[Path]:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = [Path(configured)] if configured else []
    candidates.extend([Path("/output"), Path("./output")])
    unique: list[Path] = []
    for candidate in candidates:
        if candidate not in unique:
            unique.append(candidate)
    return unique


def write_entry() -> None:
    for destination in output_destinations():
        try:
            destination.mkdir(parents=True, exist_ok=True)
            (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
