# Round 2 — assigned 2026-12-26, after verifying Round 1

Verified myself (not just trusting the log): cloned fresh, ran `python3 -m pytest -v`.
**59/59 pass in 0.36s**, including the previously-hanging test. Round 1 (Priority 0 + Workers
A–D) is genuinely complete and verified, not just claimed. Good work, especially catching
each other's bugs on review (Worker A fixing the equal-count "unsettled" bug, Worker B
rebuilding its own bad test fixture, Worker C catching its own mislabeled "seki" fixture that
wasn't actually seki, Worker D re-reading pages the first pass only skimmed). Keep that
standard — every claim in `GROK_RESPONSES.md` should carry real verification, same as here.

**Standing instruction: don't go idle waiting for the next file update.** Axel wants this
running continuously, same as the GPU side of the project. If you finish a round and this
file hasn't been updated yet, pick up the next unclaimed item from "High-value pages indexed
but not fully folded yet" in `GROK_SL_FINDINGS.md`, or deepen test coverage on an existing
module, rather than stopping. The coordinating session is also checking in on its own loop
and will keep refreshing this file — but don't wait on that as your only source of work.

## Round 2 — 4 more concurrent workers (same pattern: separate worktrees, separate files)

### Worker E — Board-to-liberty-counts extractor (the critical missing link)

Everything built in Round 1 (`hunter_types.py`, `semeai.py`) takes hand-fed liberty counts
(OL/EL/IL) as input. Real positions need those counts *computed* from an actual board state
for two fighting groups. Build this extractor, including the corner/side eyespace-size
corrections already documented in `GROK_SL_FINDINGS.md` ("Big eyes can be small in the
corner" — e.g. a centre squared-four is 5 but a corner squared-four is 3). Without this, the
pillar cluster can only be hand-tested on toy diagrams, not real games. New file:
`exact_math/board_liberties.py`.

### Worker F — Cross-validate Hunter-type classifier against the board-search seki detector

Same discipline the main escalera project uses on the GPU side (independent implementations
cross-checked against each other, not just each trusted alone). `hunter_types.py` Type 2
(no-eye, ≥2 inside liberties) is decided by a liberty-count formula; `seki.py` decides the
same question by board search. Build a test harness that generates/samples real board
positions in this category and confirms the two independent implementations agree. If they
disagree anywhere, that is a real bug to report, not something to paper over — same standard
as the main project's "constrains" checks (0 contradictions found so far across every
cross-check that's been run). New file: `tests/test_hunter_vs_board_seki_agreement.py`
(depends on Worker E's extractor if it lands first; if not, build directly against
`board.py` and note the dependency in `GROK_RESPONSES.md`).

### Worker G — Expand the eye-shape classifier with corner/side-specific variants

`eyes.py` currently covers centre shapes. `GROK_SL_FINDINGS.md` documents several
corner/side-specific variants that change status: Rectangular six in the corner (0/1/≥2 OL
thresholds), Rectangular eight in the corner, Square nine in the corner, and the general
"big eyes can be small in the corner" correction. Add these as real, tested cases — each one
has worked examples in the findings doc to test against. Extend `exact_math/eyes.py` and
`tests/test_eyes.py`.

### Worker H — Sensei's Library Batch 4

Continue from Worker D's "remaining thin items" list in `GROK_RESPONSES.md`: individual
notcher solution pages, `TwoSpaceNotchersNotFullyConnected`, full miai-value diagram
catalogues, `UnderTheStonesSacrificeShapeList`. Append Batch 4 to `GROK_SL_FINDINGS.md`,
same standard as Batch 3 (full page reads, not just thin summaries).

## Dialogue protocol — unchanged

Report into `GROK_RESPONSES.md`, append-only, with real verification output for anything
claimed done. Ask here if you hit a genuine scope question. Otherwise keep working.
