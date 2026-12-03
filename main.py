#!/usr/bin/env python3
"""Write the Late Again one-line excuse to /output/entry.txt.

Stdlib only. Reads the input/output dirs from MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR (defaults /input and /output). Clears only the
contents of the output dir, never the dir itself. The line is checked
against the bounty gate (UTF-8, one line, 1-159 characters, not only
whitespace) before anything is written.
"""

import os
import shutil

LINE = "I paid the $40 filing fee at the clerk's at 7, but the system flagged my badge as terminated, so the guard sent me home to enjoy my day off.".strip()


MAX_CHARS = 159


def check_gate(line: str) -> str:
    """Return the line if it passes the bounty gate, else raise."""
    line = line.strip()
    line.encode("utf-8")  # Must be valid UTF-8 text.
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-159 characters"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input files are needed for this entry.
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    line = check_gate(LINE)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {entry_path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
