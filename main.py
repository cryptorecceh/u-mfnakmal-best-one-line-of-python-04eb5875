"""Best One Line of Python — cache-cleaner one-liner writer.

This program carries a single line of Python that does a real, everyday
job: it hunts down every ``__pycache__`` directory under the current
folder, deletes each one, and prints how many it removed. The line is
written verbatim to ``entry.txt`` so the competition grader can run it
exactly as written.

The writer itself is deliberately boring: validate the line against the
competition gate (1-500 chars, one line, non-blank, UTF-8), write it,
then read it back and confirm the file on disk matches byte for byte.
"""

import os
import sys

# The entry: find every __pycache__ below ".", delete it, count the kills.
ENTRY = "print(sum(__import__('shutil').rmtree(p,ignore_errors=True)or 1 for p in __import__('glob').glob('**/__pycache__',recursive=True)))"

MIN_CHARS = 1
MAX_CHARS = 500


def problems(text):
    """List every gate failure in ``text``; an empty list means it passes."""
    faults = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if text.strip() == "":
        faults.append("entry is blank")
    if len(text) < MIN_CHARS:
        faults.append(
            "entry is %d chars, below the %d-char minimum"
            % (len(text), MIN_CHARS)
        )
    if len(text) > MAX_CHARS:
        faults.append(
            "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        faults.append("entry must be a single line, no line breaks")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        faults.append("entry is not valid UTF-8 text")
    return faults


def entry_path():
    """Where the entry file goes (overridable for local testing)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def write_entry():
    """Validate the line, write it to entry.txt, verify the round-trip."""
    faults = problems(ENTRY)
    if faults:
        for fault in faults:
            print("gate failed: %s" % fault, file=sys.stderr)
        return 1
    dest = entry_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(dest, "r", encoding="utf-8") as handle:
        landed = handle.read()
    if landed != ENTRY:
        print("gate failed: file on disk differs from the entry", file=sys.stderr)
        return 1
    print(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), dest))
    return 0


def main(argv):
    """Entry point: ``--check`` inspects the line, otherwise write it."""
    if "--check" in argv[1:]:
        faults = problems(ENTRY)
        print("entry: %d chars, %d words" % (len(ENTRY), len(ENTRY.split())))
        if faults:
            for fault in faults:
                print("CHECK FAILED: %s" % fault, file=sys.stderr)
            return 1
        print("CHECK OK")
        return 0
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
