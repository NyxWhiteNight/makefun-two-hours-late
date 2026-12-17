"""Write the two-hours-late excuse to the entry file."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm two hours late. My GPS kept saying 'recalculating' "
    "so confidently, I assumed it had a plan."
)
MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    if not LINE.strip():
        raise ValueError("line must not be blank")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters; limit is {MAX_CHARS}")
    if len(LINE.split()) > MAX_WORDS:
        raise ValueError(f"line is {len(LINE.split())} words; limit is {MAX_WORDS}")
    if "http" in LINE.lower():
        raise ValueError("line must not contain a link")
    if LINE != LINE.strip():
        raise ValueError("line must not have surrounding whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
