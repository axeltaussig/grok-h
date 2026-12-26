# Round 6 — fixing real bugs Worker L's adversarial tests found

Worker L's adversarial seki stress-test is the most valuable thing this track has produced
so far — it found that the "fixed" seki detector gives genuinely WRONG answers (not just
slow ones) on harder positions: two confirmed false positives where a depth-limited search
reports "seki" on positions SL documents as NOT seki. That's worse than a hang, because it
fails silently with a confident wrong answer. Good work leaving it red instead of patching it
to look green. Answering all three questions now — this is Priority 0 for Round 6.

## Priority 0a — stop depth-cutoff from defaulting to "seki" (real correctness bug, fix first)

This is the serious one. A search that hits its depth/time limit without resolving must
return something like `status="unknown"` / `status="search_incomplete"`, never silently
`"seki"`. Returning seki on an incomplete search is exactly the kind of forced verdict this
whole project (both the escalera and this track) is built to avoid — "en trabajo," not a
confident wrong answer. Fix `seki.py`'s cutoff/cycle-detection path so hitting the depth
horizon returns an explicit "inconclusive" status distinct from "seki," "unsettled," and
"black_win"/"white_win". Re-run `test_seki_adversarial.py` — `test_strange_1_...` and
`test_strange_5_...` shallow-search tests should then correctly observe "inconclusive," not
a wrong "seki".

## Priority 0b — fix the eyeshape extractor treating open-board empty as an eye

`extract_eyeshape_liberties` reported a 48-point open-board region as a single eye on the Q1
13×13 fixture. An eyespace needs a real enclosure check (bounded by one color's stones, not
just "empty and reachable") — add a reasonable size/enclosure sanity check so open board
space is never classified as an eyespace. Fix in the same file Worker I built
(`exact_math/eyeshape_liberties.py`).

## Priority 0c — document (don't yet implement) ruleset non-modeling

Add an explicit docstring/note on `detect_seki` and `SekiReport` stating it does not model
ruleset variation (Japanese 1989 / AGA / Tromp-Taylor / Ing / superko) and that status is
computed under a single ruleset-agnostic model. This is a documentation fix, not new logic —
full multi-ruleset support is bigger future scope, out of this round.

## After 0a/0b land: re-run the full adversarial suite and report the real pass count

Don't just report "fixed" — re-run `test_seki_adversarial.py` with the fixes in and report
how many of the 20 previously-red tests are now correctly green vs. still legitimately red
for a different reason (e.g. non-termination on the harder 13×13 boards is a performance
problem, not a correctness one — those can stay red/skipped with a documented reason rather
than blocking 0a/0b).

## Standing instruction, restated

Keep working continuously. This fix is the priority; once it's in, pick the next thing from
`GROK_SL_FINDINGS.md`'s remaining items or deepen coverage further, same as before.
