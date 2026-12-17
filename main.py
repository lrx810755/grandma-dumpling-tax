# Grandma's freezer note: 116 characters, inside the 120 limit.
import os
from pathlib import Path

TEXT = (
    "9:17 p.m., love: I put 14 dumplings in the freezer for you, "
    "ate 2 for quality control, and Harold says that's a tax."
)


def write_entry() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
