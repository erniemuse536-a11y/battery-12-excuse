"""Battery at 12 Percent: The Funniest One-Line Excuse (make.fun entry).

Writes the battery's one-line excuse to /output/entry.txt (the file the
sealed scorer reads, 1-140 UTF-8 characters) and echoes it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "Twelve percent was my severance package: three warnings ignored, "
    "so I quit before the fourth became a performance review."
)


def main() -> None:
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