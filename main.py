#!/usr/bin/env python3
"""Write the one-line toaster excuse to /output/entry.txt.

The competition asks for exactly one line of English, 160 characters
or fewer, in the toaster's own first-person voice, excusing why it
burnt the owner's breakfast black. Concrete petty detail wins, so
the line blames a specific owner habit: wedging the lever down with
a wooden spoon because the spring died, then walking away. The
punchline lands in the back half: the spoon and the toaster are
accomplices, and the bagel was cremated, not toasted.
"""

import os
import sys

LINE = (
    "You wedged my lever down with a wooden spoon at setting 4 "
    "because my spring died in March, then left; congratulations, "
    "we cremated your bagel together."
)

MAX_CHARS = 160
# Details the joke depends on; the self-test guards them against
# an accidental edit flattening the line into a generic excuse.
REQUIRED_DETAILS = ("wooden spoon", "setting 4", "spring died", "bagel")


def validate(line: str) -> None:
    """Raise ValueError unless the line fits the competition gate."""
    if not line.strip():
        raise ValueError("line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line has surrounding whitespace")
    if line[0] in "\"'" and line[-1] in "\"'":
        raise ValueError("line must not be wrapped in quotation marks")


def self_test() -> None:
    """Check the gate rules and that the concrete details survive."""
    validate(LINE)
    lowered = LINE.lower()
    for detail in REQUIRED_DETAILS:
        assert detail in lowered, f"missing concrete detail: {detail}"
    # First-person toaster voice, not a narrator describing one.
    assert " my " in lowered and " we " in lowered
    # The punchline verb must sit in the back half of the line.
    assert lowered.index("cremated") > len(LINE) // 2
    # Validation must actually reject the failure modes it names.
    for bad in ("", "two\nlines", "x" * (MAX_CHARS + 1), '"quoted"'):
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate accepted bad input: {bad!r}")


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main(argv: list[str]) -> int:
    self_test()
    if "--check" in argv:
        print(f"ok: {len(LINE)} characters, one line, self-test passed")
        print(LINE)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
