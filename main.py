"""Write one funny excuse for eating the last Christmas cookie."""
import os
from pathlib import Path

LINE = 'Santa left a note: "No cookies, I\'m driving." I ate it so no one could tempt him. Safety first.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
