#!/usr/bin/env python3
# The alarm clock, in its own words, explaining the silence at seven.
# Nine snooze slaps, one throw, two AA batteries: the clock resigns.

import os as _os
import sys as _sys

_PARTS = [
    "I didn't ring at 7: I finally read my job description — ",
    "get snooze-slapped nine times, get thrown across the room, ",
    "repeat daily — all for two AA batteries.",
]
ENTRY = "".join(_PARTS)
LIMIT = 200


def _destination():
    folder = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return _os.path.join(folder, "entry.txt")


def _check(text):
    assert text.strip(), "blank entry"
    assert "\n" not in text and "\r" not in text, "must stay one line"
    assert len(text) <= LIMIT, "over the character limit"


def run():
    _check(ENTRY)
    target = _destination()
    _os.makedirs(_os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(target, "r", encoding="utf-8") as fh:
        assert fh.read() == ENTRY + "\n", "written text changed"
    print(ENTRY)
    return 0


if __name__ == "__main__":
    _sys.exit(run())
