"""One-line museum placard writer.

Writes a single-line museum placard for an ordinary office object,
treated as an ancient artifact, to ``entry.txt`` inside the output
directory given by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(default ``/output``).

The program is fully deterministic: it reads nothing from disk, makes
no network calls, and always writes the same bytes. Before writing it
validates the placard against the contest gate: 1 to 180 characters,
exactly one line, not only whitespace, encoded as UTF-8. The file is
written with no trailing newline.
"""

import os
import sys

# The placard: a communal office microwave, catalogued as the hearth of
# a lost open-plan temple. Written in this session.
PLACARD = (
    "Microwave oven, c. 2019, steel and plastic. Communal hearth of the "
    "open-plan temple, where offerings were reheated at noon. "
    "Gift of the Facilities Department."
)

MAX_LENGTH = 180


def validate(text: str) -> str:
    """Check *text* against the contest gate; return it or exit(1)."""
    if not text or not text.strip():
        print("error: placard is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("error: placard must be exactly one line", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("error: placard must not start or end with a space", file=sys.stderr)
        sys.exit(1)
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            print(
                "error: placard contains a non-printable control character",
                file=sys.stderr,
            )
            sys.exit(1)
    if len(text) > MAX_LENGTH:
        print(
            "error: placard is %d characters, over the %d limit"
            % (len(text), MAX_LENGTH),
            file=sys.stderr,
        )
        sys.exit(1)
    return text


def main() -> None:
    text = validate(PLACARD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
