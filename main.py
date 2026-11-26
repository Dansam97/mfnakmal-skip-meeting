#!/usr/bin/env python3
"""make.fun entry — u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.

Writes one funny excuse line for skipping a pointless meeting to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic:
the same bytes on every run.
"""

import os

ENTRY = (
    "Sorry, I can't make it \u2014 I've hit my weekly quota of "
    "'let's circle back,' and one more might be permanent."
)


MAX_CHARS = 200


def validate(text: str) -> None:
    """Gate check, mirroring the kit: 1-200 UTF-8 chars, not only whitespace."""
    text.encode("utf-8")  # raises on non-UTF-8-encodable content
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
