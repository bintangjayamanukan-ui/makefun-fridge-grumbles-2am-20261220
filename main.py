#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM - make.fun bounty entry.

Writes a single one-line complaint, in the refrigerator's own
cold and put-upon voice, to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "That lemon half has lived here nine days rent-free; "
    "either claim your dependent or start paying me child support."
)


MAX_CHARS = 139


def validate(line: str) -> str:
    """Enforce the bounty rules: one line, 1-139 characters."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(cleaned)}"
        )
    return cleaned


def output_path() -> Path:
    """Resolve entry.txt location, honoring MAKEFUN_OUTPUT_DIR.

    An unset or blank override falls back to the default /output
    directory used by the bounty runner.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(override) if override else Path("/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
