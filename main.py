"""A rice cooker finally speaks.

After years of clicking from COOK to WARM and saying nothing else,
the appliance gets exactly one sentence. This program guards that
sentence, writes it out, and reads it back to prove the bytes match.
No network, no surprises, just steam and honesty.
"""

import os
import sys
from pathlib import Path


# The whole performance. One line, no encore.
THE_LINE = (
    "I've waited ten years to say this: you don't need less water, "
    "you need to stop opening my lid to 'check' like I lied."
)

# Competition ceiling, counted with the final newline included.
CEILING = 140

# Characters that would make a terminal (or a judge) unhappy.
FORBIDDEN_CONTROLS = frozenset(chr(code) for code in range(32)) | {"\x7f"}


class EntryProblem(ValueError):
    """Raised when the line breaks one of its own house rules."""


def rendered_bytes(text):
    """Return the exact payload: the line plus a single newline."""
    return (text + "\n").encode("utf-8")


def measure_with_newline(text):
    """Count characters the way the limit counts them."""
    return len(text) + 1


def insist_on_length(text):
    """Reject an empty line or one that busts the ceiling."""
    total = measure_with_newline(text)
    if not text:
        raise EntryProblem("the cooker stayed silent; text is empty")
    if total > CEILING:
        raise EntryProblem(
            f"line runs to {total} characters with newline; "
            f"the ceiling is {CEILING}"
        )
    return total


def insist_on_one_line(text):
    """The cooker gets one line, not a monologue with line breaks."""
    for breaker in ("\n", "\r", "\v", "\f", "\u2028", "\u2029"):
        if breaker in text:
            raise EntryProblem(
                f"found a line break ({breaker!r}); only one line is allowed"
            )


def insist_on_clean_characters(text):
    """No control characters hiding inside the sentence."""
    offenders = sorted({ch for ch in text if ch in FORBIDDEN_CONTROLS})
    if offenders:
        shown = ", ".join(repr(ch) for ch in offenders)
        raise EntryProblem(f"control characters are not welcome: {shown}")


def insist_on_tidy_edges(text):
    """No padding at either end; the lid closes flush."""
    if text != text.strip():
        raise EntryProblem("line has surrounding whitespace")
    if "  " in text:
        raise EntryProblem("line contains a double space")
    if text[-1] not in ".!?":
        raise EntryProblem("the sentence must land with final punctuation")


def validate(text):
    """Run every house rule and hand back the counted length."""
    insist_on_one_line(text)
    insist_on_clean_characters(text)
    insist_on_tidy_edges(text)
    return insist_on_length(text)


def destination_from_environment():
    """Pick entry.txt's home: MAKEFUN_OUTPUT_DIR, then MAKEFUN_OUTPUT
    (file, or directory when it is one / ends in a slash), then an
    existing /output, else ./output as the local fallback."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"

    out_value = os.environ.get("MAKEFUN_OUTPUT")
    if out_value:
        candidate = Path(out_value)
        if candidate.is_dir() or out_value.endswith(("/", os.sep)):
            return candidate / "entry.txt"
        return candidate

    shared = Path("/output")
    if shared.is_dir():
        return shared / "entry.txt"

    return Path.cwd() / "output" / "entry.txt"


def write_then_prove(target, payload):
    """Write the payload, then read it back and compare byte for byte."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    on_disk = target.read_bytes()
    if on_disk != payload:
        raise EntryProblem(
            f"read-back mismatch at {target}: "
            f"wrote {len(payload)} bytes, found {len(on_disk)}"
        )
    return on_disk


def main():
    """Validate the line, deliver it, and report where it landed."""
    counted = validate(THE_LINE)
    payload = rendered_bytes(THE_LINE)
    target = destination_from_environment()
    write_then_prove(target, payload)
    print(f"entry.txt written to {target} ({counted} chars incl. newline)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except EntryProblem as problem:
        print(f"error: {problem}", file=sys.stderr)
        sys.exit(1)
