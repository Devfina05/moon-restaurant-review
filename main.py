#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes exactly one sentence — a restaurant review of the Moon, written
as if the diner has just eaten there — to ``/output/entry.txt``, the path
the grader reads.

The sentence is a fixed string: the program is fully deterministic, reads
no input, touches no network, and needs no arguments to do its job.

Usage:
    python3 main.py                  # write the entry to /output/entry.txt
    python3 main.py --output-dir D   # write to D/entry.txt (local testing)
    python3 main.py --print          # print the sentence to stdout
    python3 main.py --verify         # re-check the written file vs the gate

The gate the entry must pass: /output/entry.txt is UTF-8 text of 1 to 240
characters, not only white space. ``--verify`` checks exactly that, plus
that the text is a single sentence on one line, that the file has no
trailing newline, that its bytes are valid UTF-8, and that its content
matches the built-in entry sentence byte for byte.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

# The entry: one sentence, one fresh comic idea. A pressurised dome, a
# tasting menu of rehydrated dust, a waiter who cannot walk to your table
# because there is no gravity to walk in — and then the bill, which is
# where the joke lands: the view of Earth is free, but the salt had to be
# shipped 384,400 km, and you are paying for it.
ENTRY = (
    "Seven courses of rehydrated dust served in a pressurised dome while "
    "the waiter drifts past in slow motion, and then a $3,800 bill arrives "
    "\u2014 the Moon\u2019s finest restaurant, where the Earthrise view is "
    "complimentary and the salt is imported."
)

DEFAULT_OUTPUT_DIR = Path("/output")
ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 240


def validate(text: str) -> list[str]:
    """Return a list of gate failures for *text* (empty means it passes)."""
    problems: list[str] = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if len(text) < 1:
        problems.append("entry is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if text != text.strip():
        problems.append("entry has leading or trailing white space")
    # No control characters: the entry is plain printable prose.
    if any(ord(ch) < 32 for ch in text):
        problems.append("entry contains control characters")
    # No accidental double spaces from string concatenation.
    if "  " in text:
        problems.append("entry contains a double space")
    # One sentence: it must end on a full stop, and no earlier full stop
    # may close a sentence (". " mid-text would mean a second sentence).
    stripped = text.strip()
    if stripped and not stripped.endswith("."):
        problems.append("entry does not end with a full stop")
    if ". " in stripped:
        problems.append("entry contains more than one sentence")
    return problems


def entry_path(output_dir: Path) -> Path:
    return output_dir / ENTRY_FILENAME


def write_entry(output_dir: Path) -> Path:
    """Validate the sentence, then write it (no trailing newline)."""
    problems = validate(ENTRY)
    if problems:
        raise ValueError("entry fails validation: " + "; ".join(problems))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = entry_path(output_dir)
    # No trailing newline: the gate counts characters, and the file is
    # the sentence itself, nothing else.
    path.write_text(ENTRY, encoding="utf-8")
    return path


def verify(output_dir: Path) -> int:
    """Re-read the written file and check it against the gate."""
    path = entry_path(output_dir)
    if not path.is_file():
        print(f"FAIL: {path} does not exist", file=sys.stderr)
        return 1
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"FAIL: {path} is not valid UTF-8 ({exc})", file=sys.stderr)
        return 1
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    # The file must be exactly the sentence, with no trailing newline.
    if raw.endswith(b"\n"):
        print(f"FAIL: {path} ends with a trailing newline", file=sys.stderr)
        return 1
    if text != ENTRY:
        print(
            "FAIL: file content differs from the built-in entry sentence",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(raw).hexdigest()
    print(f"OK: {path} holds one sentence, {len(text)} characters")
    print(f"OK: file is {len(raw)} bytes UTF-8, no trailing newline")
    print(f"OK: sha256 {digest}")
    print("OK: file content matches the built-in entry sentence exactly")
    print(text)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-sentence Moon restaurant review."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="directory to write entry.txt into (default: /output)",
    )
    parser.add_argument(
        "--print",
        dest="print_only",
        action="store_true",
        help="print the sentence to stdout instead of writing a file",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="check the written entry.txt against the gate and exit",
    )
    args = parser.parse_args(argv)

    if args.print_only:
        print(ENTRY)
        return 0
    if args.verify:
        return verify(args.output_dir)

    try:
        path = write_entry(args.output_dir)
    except ValueError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
