#!/usr/bin/env python3
"""My Houseplant Died, One Sentence — make.fun entry for
u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.

Writes the chosen single-sentence excuse to /output/entry.txt (no trailing
newline) and prints it to stdout. Python 3 stdlib only, deterministic.

The sentence is validated at runtime against the 1-200 character,
single-sentence gate before anything is written. It keeps
the joke in the plant's own petty voice: the owner came home from holiday
tanned and hydrated, so the plant balanced the water budget by dying.
"""
import os
import re
from pathlib import Path

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 200

ENTRY = (
    "I died balancing the household water budget — you returned tanned, "
    "hydrated and full of cocktails, so somebody had to be the drought."
)


def validate_entry(text: str) -> str:
    """Return *text* unchanged, or raise if it breaks the entry gate."""
    if not isinstance(text, str):
        raise TypeError("ENTRY must be a string")
    if text != text.strip():
        raise ValueError("ENTRY must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("ENTRY must be a single line")
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"ENTRY must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(text)}"
        )
    # One sentence: exactly one terminal mark, and it must end the text.
    terminal_marks = re.findall(r"[.!?]", text)
    if len(terminal_marks) != 1 or text[-1] not in ".!?":
        raise ValueError("ENTRY must be exactly one sentence")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    configured_dir = os.environ.get("OUTPUT_DIR", "").strip()
    out_dir = Path(configured_dir).expanduser() if configured_dir else Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(entry, encoding="utf-8")
        out.chmod(0o644)
        if out.read_text(encoding="utf-8") != entry:
            raise OSError("written entry.txt does not match ENTRY")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        fallback_out = fallback / "entry.txt"
        fallback_out.write_text(entry, encoding="utf-8")
        if fallback_out.read_text(encoding="utf-8") != entry:
            raise OSError("written fallback entry.txt does not match ENTRY")
    print(entry)


if __name__ == "__main__":
    main()
