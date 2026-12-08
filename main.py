"""makefun-office-oneliner: write one single-line office joke to entry.txt.

Gate: the output is UTF-8 text of 1-280 characters, not only whitespace,
written to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The output is deterministic: the same line on every run.
"""

import os
from pathlib import Path

LINE = "The fire drill went off during our all-hands, and it was the first time all year the whole company moved in the same direction."

assert 1 <= len(LINE) <= 280 and LINE.strip(), "LINE must be 1-280 non-blank chars"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(out_dir, 0o755)
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
