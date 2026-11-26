#!/usr/bin/env python3
"""The Moon Gets One Star - one-line entry.

Task: write the funniest ONE-STAR REVIEW OF THE MOON, <=120 chars,
to /output/entry.txt. Deterministic, no network.

Judge criteria (from kit RULES.txt, in order):
  1. Is a one-star review of the Moon itself (not a trip/person/place).
  2. Is funnier: bigger, quicker laugh; lands on first read.
  3. Reads like a real one-star review: rating/grievance a real
     reviewer would leave, not a slogan/poem in review clothes.
  4. Specific, surprising grievance about the Moon; AVOID the obvious
     craters / cheese / brightness jokes.
  5. Uses few characters well: every word earns its place, punchline
     lands before the limit. Moon-only joke beats swappable product joke.

Candidate drafting (scored 1-5 per criterion, total /25):

  A) "1 star. Shows the exact same face every night for 4.5 billion
      years. Zero effort, zero rotation."
     C1=5 C2=3 C3=4 C4=5 C5=4  total=21
     Tidal-locking is moon-only and specific, but "zero rotation"
     needs a beat to parse; laugh is dry, not instant.

  B) "1 star. Keeps following my car home and staring through my
      window. Creepy. No off switch."
     C1=5 C2=5 C3=5 C4=4 C5=5  total=24
     "Follows my car" is the classic childhood moon observation -
     instantly visual, moon-only, reads exactly like an aggrieved
     reviewer complaining about a stalker product. Quick laugh.

  C) "1 star. Booked a full moon, got a sliver. Changes shape every
      month and blames it on 'phases.'"
     C1=5 C2=4 C3=4 C4=4 C5=4  total=21
     Phases joke is fresh-ish, but "booked" leans trip/hotel, which
     criterion 1 warns against (complaint must be about Moon itself).

  D) "1 star. Ordered romance, got tides flooding my beach house
      and werewolves in the yard. No customer service."
     C1=4 C2=4 C3=3 C4=4 C5=3  total=18
     Two jokes compete, tides are about my house (criterion 1 risk),
     and it runs long without one clean punchline.

Winner: B (24/25) - quickest laugh, most reviewer-like voice,
moon-only grievance, tightest character use.

Revision step 1 (draft winner, before tightening):
  "1 star. Keeps following my car home and staring through my
   window. Creepy. No off switch."
  TODO next: add star glyph for instant rating read (criterion 3),
  sharpen verb choice, check <=120 chars.
"""

import os

# --- Revision step 2: star glyph for instant rating read (C3),
#     "every night" added so the stalking reads habitual like a
#     real reviewer's recurring complaint, "staring" kept for the
#     window visual. Still <=120 chars, punchline last. ---
# --- Revision step 3 (final): "through" -> "in" (tighter, C5;
#     also fewer bytes for the smaller-text tie-break). Tested
#     adding "Would not recommend." (114 chars) - rejected: it
#     dilutes "No off switch" as the closing punchline and loses
#     the size tie-break. Final line is 91 chars. ---
LINE = (
    "★ 1 star. Follows my car home every night, then stares "
    "in my window. Creepy. No off switch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
