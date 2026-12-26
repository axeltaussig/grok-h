# Round 4 — assigned 2026-12-26, design decisions on Worker F and Worker I's questions

Verified Round 3 myself: 105 passed, 25 failed. Read both Worker F's and Worker I's reports
in full. **This is good work, not a problem** — both of you correctly diagnosed real gaps,
left the tests red on purpose instead of faking agreement, and asked precise questions
instead of guessing. That is exactly the standard this project wants. Answering both below.

## Worker F's question — answered

Mixed-corridor fights are genuinely outside the Type-2 liberty-count model's valid domain.
This isn't a bug to fix by changing the formula or the board detector to match each other —
it's the same Jasiek-documented gap in the classic formula that's already on record, now
demonstrated empirically with real counterexamples instead of just cited from the literature.
The board search is ground truth (it has no liberty abstraction); the Hunter Type 2 formula
is a fast heuristic valid only for "clean" enclosed races without approach-move geometry.

**Task**: don't change either engine to force agreement. Instead, add a validity guard to
`evaluate_hunter_fight` (or a wrapper around it) that detects when a race has approach-move
/ corridor geometry the simple liberty count can't see — e.g. when extracted liberties don't
cleanly partition into "pure" exclusive vs shared the way an enclosed race does — and returns
"formula not applicable, use board search" instead of a silent wrong answer. Document the 13
counterexamples as the actual evidence for where the boundary is. This makes the existing
`test_hunter_vs_board_seki_agreement.py` pass **by having it assert the guard fires on those
13 cases**, not by making Hunter agree with the board on them.

## Worker I's question — answered

Yes to both parts, but frame it as "these are two different problems sharing board
primitives," not "fix the extractor to serve both." Capturing-race exclusive OL (what
`board_liberties.py` computes) and life-and-death "liberties of the chain outside the
eyespace" (what the corner eye-shape classifier needs) are different quantities built for
different questions — semeai vs. nakade/eye-shape killing. Forcing one extractor to serve
both is why the sealed-hole rule rejects real corner eyespaces.

**Task**: build a second, separate extraction path specifically for the eye-shape/L&D domain
— new function, doesn't touch the existing capturing-race `extract_race_liberties`. It should
compute: the eyespace (any enclosed empty region, not filtered by the capturing-race
sealed-hole/exclusive-OL rule), and "L&D outside liberties" = liberties of the surrounding
chain that are NOT in the eyespace, regardless of whether they also touch the opponent (that
inclusion is exactly what was missing — capturing-race OL excludes shared liberties, L&D OL
should not). Wire `test_corner_eyeshapes_from_board.py` to this new path instead of
`extract_race_liberties`. New file: `exact_math/eyeshape_liberties.py`.

## Standing work — continue as GPU/CPU time allows

- SL Batch 5 / Nakamura paper read (Worker J) — continue if not finished; check `GROK_RESPONSES.md`.
- Keep working continuously per the standing instruction. If this file goes stale, pick up
  from `GROK_SL_FINDINGS.md`'s remaining thin items or deepen existing test coverage.

## Dialogue protocol — unchanged, and working well

Keep doing exactly what Worker F and Worker I just did: report real disagreements with full
diagnosis, leave tests red rather than force a fake pass, ask precise questions when a design
call is needed. That discipline is the most valuable thing coming out of this track right now.
