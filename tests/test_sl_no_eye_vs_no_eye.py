"""Sensei's Library No-Eye-vs-No-Eye worked examples.

Diagrams [5], [6], [7] are the first trust gate:
  IL=2, OL1=0, OL2=0 -> seki
  OL1=1             -> sente decides
  OL1=2             -> clean win
"""

from exact_math.libgame import LibState, Outcome, naive_no_pass_outcome
from exact_math.seki import detect_seki_from_liberties
from exact_math.semeai import evaluate_liberty_race


def test_diagram_5_two_inside_zero_outside_is_seki():
    # SL dia. [5]: IL=2, OL1=0, OL2=0
    result = evaluate_liberty_race(black_exclusive=0, white_exclusive=0, shared=2)
    report = detect_seki_from_liberties(
        LibState(black_excl=0, white_excl=0, shared=2)
    )
    assert result.outcome == Outcome.SEKI
    assert report.is_seki
    assert report.fixed_point


def test_diagram_5_naive_minimax_without_pass_is_wrong():
    state = LibState(black_excl=0, white_excl=0, shared=2, to_move=1)
    naive = naive_no_pass_outcome(state)
    # Forced to fill, the player to move loses. That is not seki.
    assert naive != Outcome.SEKI
    honest = detect_seki_from_liberties(state)
    assert honest.is_seki


def test_diagram_6_one_outside_liberty_sente_decides():
    # SL dia. [6]: IL=2, OL1=1, OL2=0. White is the side with one outside liberty.
    result = evaluate_liberty_race(black_exclusive=0, white_exclusive=1, shared=2)
    report = detect_seki_from_liberties(
        LibState(black_excl=0, white_excl=1, shared=2)
    )
    assert result.outcome == Outcome.UNSETTLED
    assert report.unsettled
    assert not report.is_seki


def test_diagram_7_two_outside_liberties_clean_win():
    # SL dia. [7]: IL=2, OL1=2, OL2=0. White wins even if Black moves first.
    result = evaluate_liberty_race(black_exclusive=0, white_exclusive=2, shared=2)
    report = detect_seki_from_liberties(
        LibState(black_excl=0, white_excl=2, shared=2)
    )
    assert result.outcome == Outcome.WHITE_WIN
    assert result.winner == "white"
    assert not report.is_seki
    assert not report.unsettled


def test_fewer_than_two_inside_equal_outside_sente_kills():
    # SL section 1, examples 1 and 2: IL < 2, equal OL, sente kills.
    zero_inside = evaluate_liberty_race(4, 4, 0)
    one_inside = evaluate_liberty_race(4, 4, 1)
    assert zero_inside.outcome == Outcome.UNSETTLED
    assert one_inside.outcome == Outcome.UNSETTLED


def test_fewer_than_two_inside_more_outside_is_settled():
    # SL example 3: OL 5 vs 4, IL=1, the shorter side is dead.
    result = evaluate_liberty_race(black_exclusive=4, white_exclusive=5, shared=1)
    assert result.outcome == Outcome.WHITE_WIN
