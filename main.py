"""Drama Queen Houseplant — make.fun bounty entry.

Writes one line of text, in the voice of a houseplant nobody has
watered, to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The line: a deadpan accusation. Thirty-one days, zero water, eleven
photographs — and the turn at the end, that the plant is no longer a
plant at all, but content.

Stdlib only. No network, no clock, no randomness, no reads outside
this repository. Deterministic: the same bytes on every run.
"""

import os
import sys

# The entry. One line, 124 characters, plant's own voice.
LINE = (
    "You have watered me zero times in 31 days and photographed me "
    "eleven \u2014 at this point I am not your plant, I am your content."
)


def validate(line: str) -> str | None:
    """Return an error message if the line fails the sealed gate."""
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if not line.strip():
        return "entry must not be blank"
    if not 1 <= len(line) <= 140:
        return "entry must be 1-140 characters"
    return None


def main() -> int:
    # The sealed gate: UTF-8 text, 1 to 140 characters, not blank,
    # a single line.
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    # Verify the round-trip: what the judge will read is the line.
    with open(path, "rb") as fh:
        if fh.read() != data:
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
