# Round 5 — assigned 2026-12-26

Verified myself: 172/173 pass. Good catch on twisted-four-in-the-corner — answering that
question now, plus new work. Also: good call continuing SL batches and test-deepening while
waiting for this file to update instead of going idle — keep doing exactly that.

## Answer to the twisted-four question

Yes — add it to `_apply_corner_rules` with the same outside-liberty split as bent four
(<2 OL → ko, ≥2 OL → alive), per the Sensei's Library page you already cited. Fix `eyes.py`,
make the red test green. If any other named shape in `GROK_SL_FINDINGS.md`'s corner-specific
entries has the same bent-four-style split and isn't yet in `_apply_corner_rules`, add those
too while you're in there (check Rectangular six/eight, Square nine's OL thresholds match
what's actually coded, not just twisted four).

## Round 5 — 2 concurrent tasks

### Worker K — Wire the exact-math pillar into something the escalera repo could actually call

Everything so far is a standalone library. Build a single clean entry point — one function or
small module, e.g. `exact_math/api.py` — that takes a board position and a target group and
returns: Benson-alive (if you have that logic; check `eyes.py`/existing modules), eye-shape
classification + kill count, Hunter type + capturing-race verdict, seki status, all in one
call with one return shape. This is prep work for when `MatiFalcone/honinbo` access is
granted (still blocked, still needs Axel) — the goal is that the day access lands, there's
already a usable single interface to cross-check against the escalera's own detectors,
instead of five separate modules someone has to learn to wire together first.

### Worker L — Stress-test the seki detector against the adversarial fixtures already found

`GROK_SL_FINDINGS.md` flagged `StrangeSekis` and the `SekiWithEyesQuestion` pages as good
adversarial test fixtures for a seki detector. Build them as actual tests against
`seki.py`/`eyeshape_liberties.py`. Some of these are explicitly ruleset-split or disputed on
SL itself (moonshine, 1-eye-flaw, anti-seki) — for those, don't force a single answer; test
that the detector either handles the ruleset-dependence explicitly or clearly documents that
it doesn't model ruleset variation yet. Finding "this detector doesn't know about ruleset X"
is a valid, honest result — same standard as everything else here.

## Standing instruction, restated

Keep working continuously between file updates — don't wait idle. If this file goes stale,
keep deepening tests or mining the corpus, same as you've been doing.
