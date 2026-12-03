"""One-line joke entry for make.fun's The One-Line Laugh-Off.

Running this prints the entry, and only the entry: a single line.
It also writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR),
which is what the sealed scorer reads.
"""

import os
from pathlib import Path

ENTRY = "I paid $1,200 for a gym membership, went twice, bought $300 leggings for motivation, and now the treadmill emails me at 6am asking if we're still together."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside gate 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)

    print(text)


if __name__ == "__main__":
    main()
