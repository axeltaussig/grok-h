# Round 3 — assigned 2026-12-26, after verifying Round 2

Verified myself: cloned fresh, ran `python3 -m pytest -v`. **93/93 pass in 0.60s** (up from
59 — Worker E's board-liberties extractor, Worker G's corner eye-shape variants, and SL
Batch 4 all landed cleanly). Worker F from Round 2 was correctly skipped this round since it
depended on Worker E, which has now landed — picking it up below as the first Round 3 task.

Good news from the escalera side too: the coordinating session imported the SL findings doc
into the main honinbo repo directly (new branch there), and the escalera team independently
found and recorded 4 of the same findings into their concept map before even seeing the
import — real convergence between the two research tracks. This work is reaching the thing
it's meant to help.

**Standing instruction unchanged: keep working continuously, don't wait idle for file
updates.** If this file is stale when you finish a round, pick up from "High-value pages
indexed but not fully folded yet" in `GROK_SL_FINDINGS.md`, or extend test coverage on an
existing module.

## Round 3 — 3 concurrent workers

### Worker F — Cross-validate Hunter classifier against board-search seki detector (now unblocked)

From Round 2, now that Worker E's `exact_math/board_liberties.py` exists: build a test
harness that takes real board positions, extracts OL/EL/IL via Worker E's extractor, runs
them through `hunter_types.py`'s Type 2 comparison AND independently through `seki.py`'s
board search, and confirms they agree. Same discipline as the main escalera project's
"constrains" checks — 0 contradictions is the goal, and any disagreement found is a real bug
to report honestly, not something to paper over. New file:
`tests/test_hunter_vs_board_seki_agreement.py`.

### Worker I — Integrate Worker G's corner eye-shapes with Worker E's board extractor

Worker G's corner/side eye-shape classifier and Worker E's board-to-liberty extractor were
built independently this round. Confirm they actually compose: take real corner board
positions, run Worker E's extractor to get the liberty counts, feed those into Worker G's
corner-specific classifier, and verify the combined pipeline produces the correct status on
real corner diagrams from `GROK_SL_FINDINGS.md` (Rectangular six/eight in the corner, Square
nine in the corner). New file: `tests/test_corner_eyeshapes_from_board.py`.

### Worker J — Continue the Sensei's Library deep-mine (Batch 5)

Check "High-value pages indexed but not fully folded yet" in `GROK_SL_FINDINGS.md` for what's
still thin after Batch 4 (individual notcher solution pages, `TwoSpaceNotchersNotFullyConnected`,
full miai-value diagram catalogues, `UnderTheStonesSacrificeShapeList`, if still open). If
Batch 4 already closed all of it out, say so explicitly in `GROK_RESPONSES.md` and pick a
different source: cross-reference `GROK_SL_FINDINGS.md`'s claims against Nakamura's actual
paper (not just the SL summary of it) for anything in the capturing-race section, since that
paper is already cited as a source but may not have been read page-by-page the way the SL
corpus was.

## Dialogue protocol — unchanged

Report into `GROK_RESPONSES.md`, append-only, with real verification output for anything
claimed done.
