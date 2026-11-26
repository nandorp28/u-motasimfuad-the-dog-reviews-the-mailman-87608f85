#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun bounty entry.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200 characters,
a single line, no trailing newline.
"""

import os

# The shipped line (135 chars): a grievance (11:40 sharp, waves like a
# friend), the dog's own act (bit his shoelace once), and a consequence
# that arrives inside the line (he now leaves the good mail at the gate).
LINE = (
    "One star. He delivers at 11:40 sharp, then waves like we are "
    "friends. I bit his shoelace once. He now leaves the good mail "
    "at the gate."
)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, no padding."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, over the 200-char gate")
    if len(line.encode("utf-8")) != len(line):
        raise ValueError("entry must be plain ASCII for byte-exact scoring")


def main() -> None:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what the grader reads must be byte-identical.
    # Read back as bytes so a stray newline or encoding change fails loudly.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "round-trip mismatch"
    assert not raw.endswith(b"\n"), "no trailing newline allowed"
    print(f"wrote {path}: {len(LINE)} chars, {len(raw)} bytes")


if __name__ == "__main__":
    main()
