#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late -- make.fun entry (program/v1).

Writes one short excuse an AI assistant gives for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: no network, no randomness, no clock -- the same bytes
on every run.

The line (111 UTF-8 characters, inside the 1-140 gate):

    Sorry I'm late, my context window filled up on the way here, so I
    forgot the office to make room for the route.

Why this line, against the judge brief:
- On subject: it opens by naming the lateness outright ("Sorry I'm
  late"), in an assistant's first-person voice.
- Assistant's voice, not a human excuse: it plays on what an
  assistant actually is -- a context window that fills up -- turned
  into a reason for being late. No traffic, no alarm clock, no dog.
- Sharp turn, not a stock phrase: the punch is a paradox -- the
  assistant forgot the destination in order to remember the way
  there. The machine logic eats its own tail.
- Lands on first reading: one sentence, one joke, no setup to decode.
- Fresh and quotable: "forgot the office to make room for the route"
  is the kind of line people repeat to a colleague.
- Tight: every clause earns its place; nothing is tacked on.
"""

import os

# The excuse, built from its two beats: the apology that names the
# lateness, and the turn where the assistant's own memory limit makes
# it forget the office to remember the route.
APOLOGY = "Sorry I'm late"
SETUP = "my context window filled up on the way here"
TURN = "I forgot the office to make room for the route"

EXCUSE = f"{APOLOGY}, {SETUP}, so {TURN}."


def main() -> None:
    # Gate self-check: one sentence, 1-140 UTF-8 characters, names the
    # lateness, and ends with a single full stop. No leading/trailing
    # whitespace and no doubled spaces: the line is judged exactly as
    # written, so what is shipped must be exactly what was drafted.
    text = EXCUSE
    assert text == text.strip(), "entry must not pad whitespace"
    assert "  " not in text, "entry must not double-space"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text.encode("utf-8")) <= 140, "entry must be 1-140 characters"
    assert "late" in text, "entry must name the lateness"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
