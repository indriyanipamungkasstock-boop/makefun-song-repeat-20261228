#!/usr/bin/env python3
"""Entry for make.fun bounty: The Song on Repeat in Your Headphones the Longest.

Writes one line (1-200 characters) naming the song kept on repeat the
longest, plus the concrete replay detail that makes it ours, to
/output/entry.txt.
"""

import os

LINE = (
    "Mr. Brightside \u2014 The Killers: the drum fill at 0:17, right after "
    "\u201ccoming out of my cage\u201d \u2014 I\u2019ve replayed that one second "
    "a thousand times on night buses home since 2019."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == line, "written entry does not match"
    print(f"Wrote {len(line)} characters to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
