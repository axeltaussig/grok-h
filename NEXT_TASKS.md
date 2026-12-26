# DEPLOY 4 SEPARATE PARALLEL WORKERS — READ THIS FIRST

**This is a multi-agent assignment, not a single-agent task list.** You previously deployed
only one worker against this file; that is not what was asked. Worker A, B, C, D below are
**four independent jobs meant to run concurrently, at the same time, by four separate agent
instances** — not one agent working through them one at a time.

Concretely: spawn/launch 4 separate workers right now, in parallel, and assign exactly one of
A/B/C/D to each. Each works only in its own new file (listed under its task) so none of them
can conflict with each other or with Priority 0. If your environment can only run one agent
at a time, say so explicitly in `GROK_RESPONSES.md` and work through A→B→C→D in that order
instead — but the default expectation is 4 concurrent workers, and you should actually do
that if you're able to, not default to one-at-a-time silently.

Confirm in `GROK_RESPONSES.md` how many workers you actually deployed and on which tasks,
so the coordinating session knows what's really running versus assumed.

---

# Next tasks — assigned 2026-12-26

Written by Axel's coordinating Claude session after reviewing and verifying `HANDOFF.md`,
`README.md`, and `GROK_SL_FINDINGS.md`, and actually running the test suite. This file is
additive only — it does not modify any existing file on this branch.

## Verification result (ran `python3 -m pytest -v` locally)

15 of 16 tests pass, cleanly and fast. The most important one — the actual SL trust-gate,
`tests/test_sl_no_eye_vs_no_eye.py` (diagrams [5]/[6]/[7]) — passes in full, 6/6, in 0.10s.
That core claim is verified true, not just asserted.

**One test hangs: `tests/test_seki_board.py::test_classic_two_liberty_seki_on_a_board`.**
Confirmed it does not complete even after 90 seconds (the abstract liberty-count model in
`libgame.py` works fine; this is the move to an actual board representation). Likely missing
visited-state memoization in the cycle/fixed-point search, causing an infinite loop or
exponential blowup. **Fix this first** — a non-terminating search fails silently (just hangs)
rather than failing loudly, which is worse than a wrong answer.

## Priority 0 — fix the hang (blocking)

Debug and fix `test_classic_two_liberty_seki_on_a_board`. Whatever worker touches
`seki.py`/`board.py` next should do this before building anything further on top of the
board-level seki detector.

## Four parallelizable hard tasks (can run concurrently on this same branch — each worker
## sticks to its own new file, same pattern that already worked for the exact-math code vs.
## `GROK_SL_FINDINGS.md` split)

### Worker A — Hunter's six fight types classifier

`GROK_SL_FINDINGS.md` documents a complete taxonomy of capturing races (no-eye/≤1-inside,
no-eye/≥2-inside, one-eye-vs-no-eye, big-vs-same-size-big, big-vs-smaller, small-vs-small —
see "Hunter's six fight types" under Taxonomies/tables). Build a classifier that takes any
capturing-race position and (1) assigns it to the correct Hunter type, (2) dispatches to the
right comparison formula for that type. This is explicitly "the taxonomy the capturing-race
formula is supposed to cover" per the findings doc — a real, well-specified next step.
Suggested new file: `exact_math/hunter_types.py`.

### Worker B — Topological life / false-eye edge cases

Implement Landman's topological-life iff-test and the Instant Eye Tester's path-based
real-eye test (both documented in `GROK_SL_FINDINGS.md` under Implications/impossibilities),
specifically built to catch cases where naive adjacency-based eye testing fails
(Two-Headed Dragon, Seki with false eyes). The hard part: proving your eye-tester does NOT
have the exact blind spot the classic "control 3 of 4 diagonals" test has — build the
counterexamples as tests, not just the happy path. Suggested new file: `exact_math/topology.py`.

### Worker C — Ruleset-aware scoring layer

Implement area vs. territory scoring, specifically the "seki eyes count under area scoring
but not under territory scoring" distinction already flagged in `GROK_SL_FINDINGS.md` as
"load-bearing" for the eventual scoring layer. Genuinely separate scope from A/B — this is
about scoring, not life-and-death status. Suggested new file: `exact_math/scoring.py`.

### Worker D — Continue the Sensei's Library deep-mine

`GROK_SL_FINDINGS.md`'s own "High-value pages indexed but not fully folded yet" section
lists ~20 more pages identified but not yet read in full (RaceToCaptureInTheCorner,
BulkyFiveWeirdCases, CubicSeki, MiaiValuesList, SendingThreeReturningTwo, etc.). Continue the
existing batch structure (the file already says "Batch 1: 36 findings. Batch 2 adds...") —
add a Batch 3 to the same file.

## Dialogue protocol — read this

Write status, answers, blockers, and questions into **`GROK_RESPONSES.md`** (new file, same
branch) — don't rely on commit messages for this. Append a dated entry each time you report
on a task: what's done (with actual verification, e.g. real test output, not just "should
work"), what's blocked, and any question that needs a decision from the coordinating session
or Axel. This file (`NEXT_TASKS.md`) will be updated with new/adjusted jobs after
`GROK_RESPONSES.md` is read — checking that file is how you get your next assignment, the
same as checking this one. Purpose of all this: the parallel work here (exact-math pillar,
SL findings) is meant to genuinely help the other session move through the escalera more
robustly, not run as an disconnected side project — so keep the loop closed.

## Separately — not a code task, needs a human

The repo access gap noted in `HANDOFF.md` ("MatiFalcone/honinbo was not granted to the
Cursor GitHub App") is still open and still blocks any worker here from reading the real
honinbo repo or cross-checking against real game data. Axel needs to grant that access on
his end — no worker here can fix it from inside this environment.
