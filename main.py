#!/usr/bin/env python3
"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads entry.txt next to this script (falling back to a single line on
stdin when entry.txt is absent, e.g. at scoring time), validates it
against the bounty rules, and copies it to the output directory
(default /output) with mode 0644.

Bounty rules (Funniest Error Message for Real Life Wins,
u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b):
- exactly one sentence, an everyday human problem, good-natured;
- at most 25 words;
- includes a realistic-looking error code.

On an invalid entry the script exits 1 and writes no file, so a bad
entry can never leave a stale entry.txt behind.

The entry line is the Codex standard draft, used verbatim:
"Error 418: The toaster has finished toasting and is now simply
keeping the bread warm out of spite." — 18 words, 1 sentence,
99 characters. See GHI-CHU-KIEM-CHEO.md for how the two conflicting
Codex drafts were resolved.
"""

import os
import re
import sys
from pathlib import Path

MAX_WORDS = 25

# A realistic-looking error code: "Error 418" or "[ALM-409]".
ERROR_CODE = re.compile(r"(Error \d{3}|\[[A-Z]{3}-\d{3}\])")


def _read_entry(here: Path) -> str:
    src = here / "entry.txt"
    if src.exists():
        return src.read_text(encoding="utf-8")
    data = sys.stdin.read()
    if not data:
        raise OSError("entry.txt not found and stdin is empty")
    return data


def main() -> int:
    here = Path(__file__).resolve().parent
    try:
        text = _read_entry(here)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry: {exc}", file=sys.stderr)
        return 1

    lines = text.splitlines()
    if len(lines) != 1:
        print(f"error: entry must be exactly one line, got {len(lines)}",
              file=sys.stderr)
        return 1
    line = lines[0].strip()
    if not line:
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in line):
        print("error: entry must not contain control characters",
              file=sys.stderr)
        return 1
    words = line.split()
    if len(words) > MAX_WORDS:
        print(f"error: entry must be at most {MAX_WORDS} words, "
              f"got {len(words)}", file=sys.stderr)
        return 1
    # Exactly one sentence: a single sentence-ending mark, and it must
    # close the line (a second ".", "!" or "?" anywhere else would be
    # a second sentence, and the bounty allows only one).
    terminators = [ch for ch in line if ch in ".!?"]
    if len(terminators) != 1 or line[-1] not in ".!?":
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    # The entry is judged in English; non-ASCII bytes would break the
    # word count the judge sees, so the line must be plain ASCII.
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        print("error: entry must be plain ASCII", file=sys.stderr)
        return 1
    if not ERROR_CODE.search(line):
        print("error: entry must include a realistic error code",
              file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(line + "\n", encoding="utf-8")
        os.chmod(out_path, 0o644)
        if out_path.read_bytes() != (line + "\n").encode("utf-8"):
            print("error: verification of written entry failed",
                  file=sys.stderr)
            return 1
    except OSError as exc:
        print(f"error: cannot write output: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(words)} words, {len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
