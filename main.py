"""Write a one-sentence New Year's Day out-of-office reply."""

import os
from pathlib import Path

LINE = (
    "Happy New Year — I'm out today, this auto-reply is the only "
    "employee who showed up, so your email has just been promoted to "
    "run the office."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
