#!/usr/bin/env python3
"""Last Cookie Excuse: one-line comedy. Writes the entry text (<= 120 characters) to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, else /output)
and prints it."""
import os

TEXT = 'It entered witness protection after seeing Santa, and the safest place I could hide it was my stomach.'
LIMIT = 120


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = TEXT + "\n"  # single trailing newline, as the grader expects
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    assert len(TEXT) <= LIMIT, len(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
