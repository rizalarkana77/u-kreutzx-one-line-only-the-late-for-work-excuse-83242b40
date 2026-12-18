#!/usr/bin/env python3
"""Print one excuse for arriving late, then save it for the judges.

The gag treats the morning routine like a custody hearing: the alarm
and the navigation app each claim the other adult was in charge of
getting one sleepy human out of bed, so nobody actually did the job.
"""

import sys
from pathlib import Path

EXCUSE = (
    "I am late because my alarm and my GPS had a custody dispute over "
    "me this morning, and each one swore the other was responsible "
    "for waking me up."
)
LIMIT = 280
ENDINGS = (".", "!", "?")


def validate(text):
    """Raise ValueError unless text is one tidy sentence."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"excuse must be 1-{LIMIT} characters, got {len(text)}")
    if text.strip() != text:
        raise ValueError("excuse must not have padding at either end")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on a single line")
    # Count every full stop, bang and question mark: a second ending
    # would mean a second sentence, and the brief allows only one.
    endings_found = sum(text.count(mark) for mark in ENDINGS)
    if endings_found != 1:
        raise ValueError(
            f"excuse needs exactly one sentence ending, found {endings_found}"
        )
    if not text.endswith(ENDINGS):
        raise ValueError("excuse must finish with . ! or ?")
    text.encode("utf-8")
    return text


def destination():
    """Use /output when writable, otherwise a local output folder."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path.cwd() / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main():
    excuse = validate(EXCUSE)
    target = destination()
    target.write_text(excuse, encoding="utf-8")
    print(f"excuse filed ({len(excuse)} chars) -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
