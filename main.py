"""Write one line: the funniest excuse for missing a deadline."""

import os
from pathlib import Path

# Final: a laptop that died mid-save, a backup on the same laptop, and a
# cat that has filed a formal complaint about my priorities — the excuse
# escalates twice, landing on an absurd but sayable punchline.
LINE = (
    "My laptop died mid-save, my backup lived on the same laptop, "
    "and my cat has filed a formal complaint about my priorities."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate_entry(text):
    """Strip the text and keep it only if it is a line of 1-140 characters."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty")
    size = len(line)
    if size < MIN_LENGTH or size > MAX_LENGTH:
        raise ValueError(f"entry is {size} characters, not 1-140")
    return line


def write_entry(text, path):
    """Save validated text as UTF-8 bytes with no trailing newline.

    Makes the parent folder when needed, then reads the file back and
    raises ValueError when the bytes on disk are not what was written.
    """
    line = validate_entry(text)
    payload = line.encode("utf-8")
    target = Path(path)
    if str(target.parent) not in ("", "."):
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise ValueError("round-trip check failed: file bytes differ")
    return line


def main():
    """Write LINE to the output path and report its length."""
    destination = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    write_entry(LINE, destination)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
