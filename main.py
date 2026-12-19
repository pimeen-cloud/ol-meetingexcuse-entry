import os
from pathlib import Path

LINE = (
    "I rehearsed my update in the stairwell, nailed it, and went back "
    "to my desk convinced I'd already presented."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
