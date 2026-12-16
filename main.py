#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.

Deterministic, stdlib-only. Writes the single entry line to
/output/entry.txt when /output exists, otherwise ./entry.txt.
"""

from pathlib import Path

LINE = "emergency audit: bowl is 94% full. i did not wake you for the 94%. fix the 6%."


def output_path() -> Path:
    out_dir = Path("/output")
    if out_dir.is_dir():
        return out_dir / "entry.txt"
    return Path("entry.txt")


def main() -> None:
    assert len(LINE) <= 120, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
