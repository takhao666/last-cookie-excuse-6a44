#!/usr/bin/env python3
"""Last Cookie Excuse: one-line comedy (<= 120 characters).

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (else /output)
and prints it. The joke: the cookie saw Santa, so it needed witness
protection, and the safest hiding place was the speaker's stomach.
"""
import os

TEXT = 'It entered witness protection after seeing Santa, and the safest place I could hide it was my stomach.'
LIMIT = 120


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = TEXT + "\n"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    assert len(TEXT) <= LIMIT, len(TEXT)
    assert "\n" not in TEXT  # exactly one line, as the bout requires
    print(TEXT)


if __name__ == "__main__":
    main()
