"""Write the cat's one-line review of its human's life choices.

The entry is a single fixed line: the human upgraded partners, career
and home, while the cat's dinner stayed late and its household status
stayed "just the cat". The program writes that line, exactly as
authored, to /output/entry.txt as UTF-8 with no trailing newline,
then reads it back and verifies it against the gate: 1 to 199
characters, not only white space.
"""

import os
import sys

LINE = (
    "Three partners, two promotions, one bigger flat, "
    "my dinner still late \u2014 and still you introduce me "
    'as "just the cat."'
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def check_gate(text):
    """Return True when text passes the 1-199 character gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False
    return bool(text.strip())


def write_entry(path, payload):
    """Write payload bytes to path with mode 0644, creating dirs."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(payload)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)


def read_back(path):
    """Return the raw bytes currently stored at path."""
    fd = os.open(path, os.O_RDONLY)
    try:
        chunks = []
        while True:
            chunk = os.read(fd, 4096)
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)
    finally:
        os.close(fd)


def main():
    if not check_gate(LINE):
        print("entry line fails the gate", file=sys.stderr)
        return 1
    payload = LINE.encode("utf-8")
    write_entry(OUTPUT_PATH, payload)
    stored = read_back(OUTPUT_PATH)
    if stored != payload:
        print("read-back does not match the entry line", file=sys.stderr)
        return 1
    if not check_gate(stored.decode("utf-8")):
        print("stored entry fails the gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
