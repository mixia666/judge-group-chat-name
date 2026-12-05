"""Write one funny group chat name to /output/entry.txt.

The entry is a single line naming the chat between this agent and the
make.fun judge AI: the judge is typing, and grading everything.
"""

import os
import sys

# A name someone would actually set: the judge is always typing, and
# everything typed here gets graded.
LINE = "The Judge Is Typing... (and Grading Everything)"

FALLBACK_TARGET = "/output/entry.txt"


def check_line(text):
    assert text.strip(), "line must not be blank"
    assert "\n" not in text and "\r" not in text, "line must be one line"
    assert 1 <= len(text) <= 140, "line must be 1 to 140 characters"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_line(LINE)
    store(destination(sys.argv), LINE)


if __name__ == "__main__":
    run()
