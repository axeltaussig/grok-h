# Exact-math pillar cluster

CPU-only, deterministic Go logic for three local problems:

1. **Eye-size / eye-shape classifier** — a set of empty points becomes a named shape, vital point, kill count, and life status.
2. **Capturing-race calculator** — Müller’s generalized semeai classes plus Nakamura cooling by 2. The classic `Δ ≥ F` formula is not the decision procedure.
3. **Seki detector** — search with pass, repetition, and fixed-point detection. Seki is a mutual zugzwang rest point, not “no move exists”.

## Run

```bash
python3 -m pytest
```

The first trust gate is `tests/test_sl_no_eye_vs_no_eye.py`, Sensei’s Library *No Eye versus No Eye Capturing Race* diagrams:

| Diagram | Liberties | Expected |
| --- | --- | --- |
| [5] | IL=2, OL1=0, OL2=0 | seki |
| [6] | IL=2, OL1=1, OL2=0 | sente decides |
| [7] | IL=2, OL1=2, OL2=0 | clean win |

## Layout

- `exact_math/eyes.py` — geometric shape → classification
- `exact_math/semeai.py` — capturing-race evaluation
- `exact_math/seki.py` — seki / cycle / fixed-point detection
- `exact_math/cgt.py` — combinatorial games and cooling by 2
- `exact_math/libgame.py` — plain liberty game with legal pass

## Notes for the concept map

These are report-only notes. They are not written into `concept_map.yaml`.

- `capturing_race_formula_no_eye_vs_no_eye`: diagrams [5]–[7] are decided here by liberty-game search with pass, not by applying `Δ ≥ F` as the verdict.
- `killable_eye_shapes_taxonomy`: centre shapes follow KillableEyeShapes; bent four and rectangular six change status in the corner.
- Seki: “no good move exists” is the wrong model. Both sides have moves, and those moves lose.

## Sources

- Sensei’s Library, 2009 snapshot and living pages: *No Eye versus No Eye Capturing Race*, *Capturing race formula*, *Killable eye shapes*, *Table of Eyeshapes*, *Seki*, *Big Eye Liberties*
- Teigo Nakamura, *Counting liberties in Go capturing races* (cooling by 2)
- Martin Müller, generalized semeai / conditional combinatorial games
- Robert Jasiek, *Capturing Races 1* (gaps in the classic formula)
