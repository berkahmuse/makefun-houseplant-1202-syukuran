"""Houseplant complaint entry: writes one text to /output/entry.txt.

The line is a deadpan text from a plant ghosted for seven days:
the dust settling on its leaves has become its longest relationship.

Revision: the gate limits (UTF-8, 1-140 characters, one line of at
most 20 words) are validated explicitly before writing, and the file
is written atomically via a temporary file in the output directory,
so a crashed run can never leave a half-written entry behind.
"""

import os
import tempfile

LINE = (
    "Day seven, no water: you ghosted me so completely "
    "the dust on my leaves is my longest relationship."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line: str) -> str:
    """Return the exact payload, or raise if it would fail the gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    payload = line + "\n"
    payload.encode("utf-8")  # gate requires UTF-8 text
    return payload


def write_atomically(path: str, payload: str) -> None:
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        # mkstemp creates mode 0600; the grader reads as another user.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    write_atomically("/output/entry.txt", validate(LINE))


if __name__ == "__main__":
    main()
