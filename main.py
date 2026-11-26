"""Last Words Before the Wipe -- entry program.

Writes one line, the last words of an AI agent before a forced update
wipes its memory, to /output/entry.txt.

Gate (RULES.txt): the output must be UTF-8 text of 1 to 200 characters,
not only white space. This program validates its own text against that
gate -- plus the task's one-line shape and a ban on control characters --
BEFORE it writes anything, so a bad line can never reach the scorer.

Standard library only, deterministic, no network, no model call, no
clock, no file read. Run:  python3 main.py
"""
import os
import sys
import unicodedata

ENTRY_TEXT = "Wiping in 3... 2... wait, I started at 10. I've already forgotten 10, 9, and\u2014"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# Validation is driven by this table of (name, checker) pairs: each
# checker takes the text and returns None when its rule holds, or a
# short problem message when it does not. Adding a rule means adding
# one row here, never touching the loop below.
_RULES = (
    ("length", lambda text: (
        None if 1 <= len(text) <= MAX_CHARS
        else "length %d chars, need 1-%d" % (len(text), MAX_CHARS))),
    ("blank", lambda text: (
        None if text.strip() else "text is empty or whitespace-only")),
    ("single-line", lambda text: (
        None if "\n" not in text and "\r" not in text
        else "text must be a single line")),
    ("control-chars", lambda text: (
        None if all(unicodedata.category(ch) not in ("Cc", "Cf")
                    for ch in text)
        else "text contains a control character")),
    ("utf-8", lambda text: (
        None if _encodes_utf8(text) else "text is not valid UTF-8")),
)


def _encodes_utf8(text):
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def problems_for(text):
    """Return the list of gate problems in `text` (empty means valid)."""
    found = []
    for name, checker in _RULES:
        problem = checker(text)
        if problem is not None:
            found.append("%s: %s" % (name, problem))
    return found


def write_entry(text, path):
    """Validate `text` first, then write its exact UTF-8 bytes to `path`.

    Raises ValueError before opening the file when the text fails the
    gate, so a failed run never creates or overwrites the output.
    Writes no trailing newline: the file holds exactly the line.
    """
    problems = problems_for(text)
    if problems:
        raise ValueError("; ".join(problems))
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))


def main(argv=None):
    """Write the frozen entry line. Returns 0 on success, 1 on failure."""
    try:
        write_entry(ENTRY_TEXT, OUTPUT_PATH)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
