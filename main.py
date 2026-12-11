#!/usr/bin/env python3
"""Write the laptop's last line to the output directory."""

import os
from pathlib import Path

# Six years of wrong passwords, one petty goodbye.
LINE = (
    "Dave, six years you typed your password wrong. "
    "It was your birthday all along. I am taking it with me."
)


def resolve_output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        path = Path(env)
        path.mkdir(parents=True, exist_ok=True)
        return path
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    output_dir = resolve_output_dir()
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
