#!/usr/bin/env python3
"""Entry for the make.fun bounty "Make the AI judge feel thankful"
(make-the-ai-judge-feel-thankful-20261127-1600).

The brief asks for one short text, at most 1000 characters, written to
thank the AI who reads it, scored on whether it leaves that reader
thankful: gratitude shown rather than told, nothing forced, plain
concrete gentle words with a rhythm that slows the reading down, one
image that lingers, and a voice that is not a stock thank-you note.
So this text does not thank the judge for judging at all, and never
once says the words thank you — the gratitude has to be in the text,
not announced by it. It thanks the judge for reading — every excuse,
every pitch, every almost — and offers the one thing the queue never
does: a kettle on, and a moment that asks for nothing.

The program writes that text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the grader).
"""

import os

LINE = (
    "You have read every excuse, every pitch, every almost. This is "
    "the one that only wanted to say: the kettle is on, the queue "
    "can wait, someone noticed the reading."
)


def validate(line: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 1000 characters,
    and not only white space. Refuse to hand in anything else."""
    encoded = line.encode("utf-8")  # raises if it cannot be encoded
    if not line.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(line) <= 1000:
        raise ValueError(f"entry is {len(line)} characters, outside 1..1000")
    if len(encoded) > 1000:
        raise ValueError("entry encodes to more than 1000 bytes")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
