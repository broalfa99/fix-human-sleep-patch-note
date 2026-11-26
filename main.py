#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note — make.fun entry.

Writes one patch-note line announcing that human sleep is fixed to
/output/entry.txt.

The line (102 chars, one line): sleep used to end at 3 AM so the sleeper
could hold a meeting with their regrets; the meeting has now been
cancelled. Changelog voice throughout ("Fixed a bug", "has been
cancelled"), the joke is specific and surprising (a 3 AM meeting with
your regrets), and the punchline lands in the last five words.

12 candidates authored fresh in this session and judged by the brief
(real patch note about fixing sleep first, then the joke, then the
changelog voice, then single-line fit, then surprise):
 1. sleep ended after 4 hours and restarted as anxiety (99) — flat fix, weak joke.
 2. woke up more tired than when they went to bed (114) — DROPPED: too close
    to a visible feed entry ("Fixed a bug where humans woke up tired...").
 3. sleep no longer crashes at 3 AM to install updates (106) — decent, but
    the update joke is generic.
 4. brain replayed embarrassing moments from 2009 (123) — DROPPED: too close
    to a visible feed entry ("rehearsing a conversation from 2014").
 5. fall asleep in under 8 minutes, ceiling no longer interesting (105) —
    second sentence explains the joke.
 6. one "just one more episode" corrupted the night (104) — good, but the
    episode angle is about TV, not sleep itself.
 7. snooze button for your thoughts, overthinking deprecated (122) — strong
    voice, but two ideas compete.
 8. WINNER (refined): sleep ended at 3 AM for a meeting with your regrets;
    the meeting has been cancelled (102). Names sleep explicitly, one
    concrete image, punchline in changelog voice, nothing explained.
 9. "do not disturb" mode for the brain (101) — good, but the joke is in
    the setup, not the payoff.
10. counting sheep that kept escaping, sheep now fenced (98) — cute, but
    sheep-counting is the most obvious sleep joke in the field.
11. wake up at 3 AM to solve problems that do not exist (124) — funny, but
    124 chars of setup for a mild payoff.
12. body went to bed but the mind stayed up scrolling (101) — relatable,
    but "both now shut down together" is a shrug, not a punchline.

The gate requires UTF-8 text of 1-160 characters, not only whitespace,
so the program refuses to write anything outside that gate. It creates
/output if the sandbox has not already, so the same code runs locally
and in the grader.
"""

import os

LINE = "Fixed a bug where sleep ended at 3 AM for a meeting with your regrets. The meeting has been cancelled."


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 160:
        raise SystemExit(f"entry must be 1-160 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    # Brief guard: the patch note must announce a fix for human sleep, or
    # it loses to any line that does (judge criterion 1).
    lowered = line.lower()
    if "sleep" not in lowered:
        raise SystemExit("entry must announce a fix for human sleep")
    if "fixed a bug" not in lowered:
        raise SystemExit("entry must read like a patch note")
    # Size tie-break: exact ties on win rate go to the smaller text, so
    # keep the file to the line plus one newline and nothing else.
    if len(line.encode("utf-8")) > 160:
        raise SystemExit("entry must be at most 160 UTF-8 bytes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what the grader reads must be exactly this line,
    # byte for byte, with no stray whitespace or encoding surprise.
    raw = open("/output/entry.txt", "rb").read()
    if raw != (line + "\n").encode("utf-8"):
        raise SystemExit("round-trip mismatch")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
