"""Write one funny excuse for eating the last Christmas cookie."""
import os
from pathlib import Path

LINE = (
    'Santa left a note: "No cookies, I\'m driving the sleigh." '
    "I ate the last one so nobody could tempt him. Safety first."
)


def main() -> None:
    if len(LINE) > 120 or "\n" in LINE:
        raise ValueError("Entry must be one line of at most 120 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
