# Exact-math handoff

CPU-only Go logic on branch `grok-honinbo`: eye classifier, capturing-race calculator, seki detector.

## Sensei’s Library diagrams [5] [6] [7]

From *No Eye versus No Eye Capturing Race*. Shared inside liberties `IL = 2`. Evaluated by liberty-game search with pass, not by treating `Δ ≥ F` as the verdict.

| Diagram | Liberties | Expected |
| --- | --- | --- |
| [5] | IL=2, OL1=0, OL2=0 | **seki** (mutual zugzwang rest point; both sides have fills, those fills lose) |
| [6] | IL=2, OL1=1, OL2=0 | **sente decides** (unsettled: the side with the outside liberty kills if first; the other can make seki) |
| [7] | IL=2, OL1=2, OL2=0 | **clean win** for the side with two outside liberties, even if the other moves first |

Trust-gate tests: `tests/test_sl_no_eye_vs_no_eye.py`.

Current liberty-game results on those counts:

- [5] `evaluate_liberty_race(0, 0, 2)` → `seki`
- [6] `evaluate_liberty_race(0, 1, 2)` → `unsettled`
- [7] `evaluate_liberty_race(0, 2, 2)` → `white_win`

Naive minimax without pass on [5] reports a forced loss, which is the modelling error the seki detector must not repeat.

## Last-shared-liberty capture bug and fix

**Bug:** Filling the last shared liberty of two eyeless groups puts both liberty counts at 0. A naive suicide check then rejects the move (or scores both dead). In Go, captured stones come off first: the opponent is captured, and the capturing stone lives on the emptied points.

**Fix:** `exact_math/libgame.py` `_after_move(..., filled_shared=True)`. If the opponent has 0 liberties after a shared fill, the mover captures even when their own count is also 0. Suicide is only illegal when the opponent still has liberties. `Board.play` uses the same order: remove captured neighbours, then reject true suicide.

This is why [5] is seki with two shared liberties (the second fill *does* capture) and why a one-shared-liberty, zero-outside fight is sente-kills, not seki.

## What this environment could not use

- **MatiFalcone/honinbo** was not granted to the Cursor GitHub App, so this VM could not clone or search that repo as a source.
- **Desktop path** for a local honinbo checkout is not visible from this VM.

Sources used instead: Sensei’s Library 2009 snapshot pages under `docs/sources/`, Nakamura *Counting liberties in Go capturing races*, Müller generalized semeai.

## Do not touch (sibling / other workers)

Do not edit `concept_map.yaml`, `CONCEPT_MAP.md`, `level_registry.yaml`, `RESUME.md`, or `GROK_SL_FINDINGS.md`.
