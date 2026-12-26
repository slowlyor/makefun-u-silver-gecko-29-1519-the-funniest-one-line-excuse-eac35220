#!/usr/bin/env python3
"""Write one funny excuse for dozing off in a meeting.

The joke leans on a pain everyone recognises: the meeting that was
sold as a quick five-minute sync but somehow keeps going. Waking up
in its "director's cut" and fearing a sequel turns a sheepish apology
into a small, specific complaint about the meeting itself, which is
exactly what a caught-out worker might blurt to get a laugh and move
the room on.
"""

import os
import sys

# Keep imports honest under the grader's `python3 -P -s` flags.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EXCUSE = (
    "Sorry — I dozed off in the 'quick five-minute sync' and woke "
    "up in the director's cut; please tell me this isn't the sequel."
)

MAX_CHARS = 160


def output_path():
    """Return where the entry text belongs.

    The grader mounts /output for the artifact. When running locally
    that directory may not exist or may not be writable, so fall back
    to a local output folder instead of crashing.
    """
    preferred = "/output"
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join(preferred, "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    line = " ".join(EXCUSE.split())
    if not line or len(line) > MAX_CHARS:
        raise ValueError("excuse must be 1..160 characters")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)} characters -> {path})")


if __name__ == "__main__":
    main()
