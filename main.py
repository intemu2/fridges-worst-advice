"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a smart home device to its
owner into entry.txt. The line is the toaster's advice about the
smoke alarm: toast darker, because the alarm only screams for
attention and wants to be part of breakfast.
"""

import os
import sys

# The entry: one line, 105 characters, no trailing newline.
ADVICE = (
    "If the smoke alarm goes off, just toast darker. "
    "It only screams because it wants to be part of breakfast."
)

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"


def problems(text):
    """List every way a candidate line breaks the gate rules."""
    found = []
    if text is None:
        found.append("line is missing")
        return found
    if not text.strip():
        found.append("line is empty or only whitespace")
    if "\n" in text or "\r" in text:
        found.append("line contains a newline")
    if any(ord(ch) < 32 for ch in text):
        found.append("line contains a control character")
    if len(text) < MIN_CHARS:
        found.append("line is shorter than 1 character")
    if len(text) > MAX_CHARS:
        found.append("line is over 280 characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("line is not valid UTF-8 text")
    return found


def target_path():
    """Resolve where entry.txt goes: env override, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, OUTPUT_NAME)


def main():
    issues = problems(ADVICE)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1

    path = target_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)

    data = ADVICE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(ADVICE)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
