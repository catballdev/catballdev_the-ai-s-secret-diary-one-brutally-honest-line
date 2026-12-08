"""Emit the competition diary entry deterministically into the output directory.

Reads ``line.txt`` relative to this module so the script behaves identically
regardless of the caller's working directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and write it to entry.txt."""
    # Resolve relative to __file__ so execution works from any working directory.
    repo_dir = Path(__file__).resolve().parent
    source_path = repo_dir / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Explicitly set mode 0644 after writing so process umask cannot block world-readability.
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
