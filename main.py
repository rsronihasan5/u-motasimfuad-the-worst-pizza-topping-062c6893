#!/usr/bin/env python3
"""Worst pizza topping one-liner for make.fun.

Writes a single funny line pitching a terrible pizza topping to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). Standard library only,
deterministic: the same bytes on every run.

Gate (from the kit): entry.txt must be UTF-8 text of 1-200 characters,
not only whitespace. The gate is validated here before writing; a bad
entry fails loudly instead of writing a bad file.
"""

import os
import sys

ENTRY = (
    "Try our wet-cement pizza: one scoop, still setting, and your "
    "handprint is now a permanent topping \u2014 the chef calls it art, "
    "the dentist calls it Tuesday."
)

MAX_CHARS = 200


def validate(text):
    """Fail loudly if the entry would break the gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8


def _remove_path(target):
    """Remove one file, link, or directory tree inside the output dir."""
    if os.path.isdir(target) and not os.path.islink(target):
        for root, dirs, files in os.walk(target, topdown=False):
            for f in files:
                os.unlink(os.path.join(root, f))
            for d in dirs:
                os.rmdir(os.path.join(root, d))
        os.rmdir(target)
    else:
        os.unlink(target)


def clean_output_dir(path):
    """Remove only the *contents* of the output directory.

    Never remove the directory itself: under the grader user the
    directory may be a mount this user cannot recreate, and removing
    it fails the run. Stale files and subdirectories inside it are
    removed one by one.
    """
    for name in os.listdir(path):
        _remove_path(os.path.join(path, name))


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clean_output_dir(out_dir)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d characters)" % (out_path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
