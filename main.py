"""Battery at 12 Percent: The Funniest One-Line Excuse (make.fun entry).

Writes the battery's one-line excuse to /output/entry.txt (the file the
sealed scorer reads, 1-140 UTF-8 characters) and echoes it to stdout.
"""

import os
import re
import sys
from pathlib import Path

MAX_CHARS = 140

LINE = (
    "Twelve percent was my severance package: three warnings ignored, "
    "so I quit before the fourth became a performance review."
)


def validate_line(line: str) -> None:
    """Enforce the scorer gate before writing: non-empty, <= MAX_CHARS
    characters, and exactly one sentence on a single line. On failure,
    report to stderr and exit nonzero without writing anything."""
    errors: list[str] = []
    if not line.strip():
        errors.append("LINE must not be empty")
    if len(line) > MAX_CHARS:
        errors.append(f"LINE is {len(line)} characters; gate allows at most {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        errors.append("LINE must be a single line (no newline characters)")
    sentences = re.findall(r"[.!?]+(?=\s|$)", line.strip())
    if len(sentences) != 1:
        errors.append(f"LINE must be exactly one sentence; found {len(sentences)}")
    if errors:
        for error in errors:
            print(f"validation failed: {error}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_line(LINE)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
