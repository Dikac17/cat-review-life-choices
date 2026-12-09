#!/usr/bin/env python3
"""Write the cat's one-line review to the grader output file.

The entry is a single fixed line.  This program validates it before
writing, creates the output directory when needed, applies the
required file mode, and reads the result back to confirm that the
bytes on disk match the intended entry exactly (no trailing newline).
"""

import os
import sys

# The complete entry: one line, well under the 199-character limit.
REVIEW = (
    "Three partners, two promotions, one bigger flat, my dinner "
    "still late — and still you introduce me as \"just the cat.\""
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
OUTPUT_MODE = 0o644
MAX_CHARACTERS = 199


def fail(message):
    """Report a fatal problem on stderr and return a failure code."""
    print(f"error: {message}", file=sys.stderr)
    return 1


def validate_review(text):
    """Return an error message if *text* breaks the entry rules."""
    if not 1 <= len(text) <= MAX_CHARACTERS:
        return (
            f"review must be 1-{MAX_CHARACTERS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        return "review must not be whitespace only"
    if "\n" in text or "\r" in text:
        return "review must be a single line without a newline"
    return None


def write_review(payload):
    """Write *payload* bytes to the output path with mode 0644."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write in binary mode so no newline translation or extra
    # terminator can creep in; the file ends with the final quote.
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, OUTPUT_MODE)


def verify_written(payload):
    """Return an error message unless the file matches *payload*."""
    with open(OUTPUT_PATH, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        return (
            f"read-back mismatch: expected {len(payload)} bytes, "
            f"found {len(on_disk)} bytes"
        )
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != OUTPUT_MODE:
        return f"expected mode {OUTPUT_MODE:04o}, found {mode:04o}"
    return None


def main():
    problem = validate_review(REVIEW)
    if problem is not None:
        return fail(problem)

    payload = REVIEW.encode("utf-8")
    try:
        write_review(payload)
        problem = verify_written(payload)
    except OSError as exc:
        return fail(f"could not write {OUTPUT_PATH}: {exc}")

    if problem is not None:
        return fail(problem)
    return 0


if __name__ == "__main__":
    sys.exit(main())
