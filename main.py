"""My Houseplant Died, One Sentence: Its Funniest Excuse entry.

Writes the single entry sentence to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Your nephew fed me three hamburger crumbs because my trap "
    "'looked hungry,' so now I'm rotting like a tiny closed restaurant."
)


def output_path() -> Path:
    """Return the entry file path inside the configured output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def check_entry(line: str) -> str:
    """Refuse to write anything but one sentence of 1 to 200 characters."""
    if not line.strip() or "\n" in line or not 1 <= len(line) <= 200:
        raise ValueError("entry must be one sentence of 1 to 200 characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    return line


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(check_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
