"""Hunter's six fight types: classification and per-type comparison.

Worked counts follow Sensei's Library / Hunter:
No Eye versus No Eye, Eye versus No Eye, Eye versus Eye.
"""

import pytest

from exact_math.hunter_types import (
    HunterType,
    SideEyes,
    canonical_eye_liberties,
    classify_hunter_type,
    evaluate_hunter_fight,
)
from exact_math.libgame import Outcome
from exact_math.semeai import evaluate_liberty_race


def test_canonical_big_eye_liberties():
    assert [canonical_eye_liberties(n) for n in range(1, 8)] == [1, 2, 3, 5, 8, 12, 17]


def test_small_eye_means_size_equals_liberties():
    assert SideEyes(outside=0, eye_size=2, eye_liberties=2).small_eye
    assert SideEyes(outside=0, eye_size=3).small_eye
    assert SideEyes(outside=0, eye_size=3).resolved_eye_liberties == 3
    # Centre 4-space is big: 4 points, 5 liberties.
    four = SideEyes(outside=1, eye_size=4)
    assert four.big_eye
    assert four.resolved_eye_liberties == 5
    # Corner-small 4-space: 3 liberties, not 5.
    corner = SideEyes(outside=0, eye_size=4, eye_liberties=3)
    assert corner.small_eye
    assert not corner.big_eye
    # Reduced centre 4-space still has 4 EL, still a big eye.
    reduced = SideEyes(outside=0, eye_size=4, eye_liberties=4)
    assert reduced.big_eye


def test_classify_all_six_types():
    no_eye = SideEyes(outside=3)
    small = SideEyes(outside=1, eye_size=2, eye_liberties=2)
    big4 = SideEyes(outside=0, eye_size=4, eye_liberties=5)
    big5 = SideEyes(outside=0, eye_size=5, eye_liberties=8)

    assert classify_hunter_type(no_eye, no_eye, 0) == HunterType.NO_EYE_AT_MOST_ONE_INSIDE
    assert classify_hunter_type(no_eye, no_eye, 1) == HunterType.NO_EYE_AT_MOST_ONE_INSIDE
    assert classify_hunter_type(no_eye, no_eye, 2) == HunterType.NO_EYE_AT_LEAST_TWO_INSIDE
    assert classify_hunter_type(small, no_eye, 2) == HunterType.ONE_EYE_VS_NO_EYE
    assert classify_hunter_type(no_eye, big4, 1) == HunterType.ONE_EYE_VS_NO_EYE
    assert classify_hunter_type(big4, big4, 1) == HunterType.BIG_VS_SAME_SIZE_BIG
    assert classify_hunter_type(big5, big4, 2) == HunterType.BIG_VS_SMALLER
    assert classify_hunter_type(big4, small, 2) == HunterType.BIG_VS_SMALLER
    assert classify_hunter_type(small, small, 1) == HunterType.SMALL_VS_SMALL


def test_type1_equal_outside_sente_kills():
    # SL no-eye examples 1 and 2: IL 0 or 1, OL 4 vs 4, sente kills.
    black = SideEyes(outside=4)
    white = SideEyes(outside=4)
    for shared in (0, 1):
        assert classify_hunter_type(black, white, shared) == HunterType.NO_EYE_AT_MOST_ONE_INSIDE
        report = evaluate_hunter_fight(black, white, shared=shared)
        assert report.outcome == Outcome.UNSETTLED
        assert report.winner is None
        assert not report.seki_possible
        assert report.black_count == report.white_count == 4


def test_type1_more_outside_is_settled():
    # SL example 3: OL 5 vs 4, IL=1, shorter side dead. Approach already in OL.
    black = SideEyes(outside=4)
    white = SideEyes(outside=5)
    report = evaluate_hunter_fight(black, white, shared=1)
    assert report.hunter_type == HunterType.NO_EYE_AT_MOST_ONE_INSIDE
    assert report.outcome == Outcome.WHITE_WIN
    assert report.winner == "white"


def test_type2_diagrams_5_6_7():
    none = SideEyes(outside=0)
    one = SideEyes(outside=1)
    two = SideEyes(outside=2)
    assert classify_hunter_type(none, none, 2) == HunterType.NO_EYE_AT_LEAST_TWO_INSIDE
    d5 = evaluate_hunter_fight(none, none, 2)
    d6 = evaluate_hunter_fight(none, one, 2)
    d7 = evaluate_hunter_fight(none, two, 2)
    assert d5.outcome == Outcome.SEKI
    assert d6.outcome == Outcome.UNSETTLED
    assert d7.outcome == Outcome.WHITE_WIN
    assert d7.winner == "white"
    # Same verdicts as liberty-game search, the project's no-eye trust gate.
    assert evaluate_liberty_race(0, 0, 2).outcome == d5.outcome
    assert evaluate_liberty_race(0, 1, 2).outcome == d6.outcome
    assert evaluate_liberty_race(0, 2, 2).outcome == d7.outcome


def test_type2_il3_seki_threshold():
    # F = IL-1 = 2. Δ=1 → seki; Δ=2 → sente; Δ=3 → clean win.
    zero = SideEyes(outside=0)
    assert evaluate_hunter_fight(zero, SideEyes(outside=1), 3).outcome == Outcome.SEKI
    assert evaluate_hunter_fight(zero, SideEyes(outside=2), 3).outcome == Outcome.UNSETTLED
    won = evaluate_hunter_fight(zero, SideEyes(outside=3), 3)
    assert won.outcome == Outcome.WHITE_WIN
    assert won.seki_possible


def test_type3_sl_example_no_eye_cannot_win():
    # Eye vs no eye: correct counts 5 vs 4; the 4-side is dead even with sente.
    no_eye = SideEyes(outside=4)
    eye = SideEyes(outside=1, eye_size=2, eye_liberties=2)
    report = evaluate_hunter_fight(no_eye, eye, shared=2)
    assert report.hunter_type == HunterType.ONE_EYE_VS_NO_EYE
    assert report.black_count == 4
    assert report.white_count == 1 + 2 + 2
    assert report.outcome == Outcome.WHITE_WIN
    assert not report.seki_possible


def test_type3_equal_count_sente_kills():
    eye = SideEyes(outside=0, eye_size=1, eye_liberties=1)
    no_eye = SideEyes(outside=3)
    report = evaluate_hunter_fight(eye, no_eye, shared=2)
    assert report.hunter_type == HunterType.ONE_EYE_VS_NO_EYE
    assert report.black_count == report.white_count == 3
    assert report.outcome == Outcome.UNSETTLED
    assert not report.seki_possible


def test_type3_corner_race_equal_exclusives():
    # Race to capture in the corner, continuation 1: type 3, IL=0,
    # both 3 exclusive liberties, sente kills.
    eye = SideEyes(outside=2, eye_size=1, eye_liberties=1)
    no_eye = SideEyes(outside=3)
    report = evaluate_hunter_fight(eye, no_eye, shared=0, to_move="white")
    assert report.hunter_type == HunterType.ONE_EYE_VS_NO_EYE
    assert report.black_count == report.white_count == 3
    assert report.outcome == Outcome.UNSETTLED


def test_type3_infers_big_eye_liberties():
    # 4-space eye contributes 5 EL, not 4.
    eye = SideEyes(outside=1, eye_size=4)
    no_eye = SideEyes(outside=7)
    report = evaluate_hunter_fight(eye, no_eye, shared=2)
    assert report.black_count == 1 + 5 + 2
    assert report.white_count == 7
    assert report.outcome == Outcome.BLACK_WIN


def test_type6_equal_small_eyes_one_inside_is_seki():
    # SL small-vs-small example 1: both 2 EL, 0 OL, IL=1 → seki.
    small = SideEyes(outside=0, eye_size=2, eye_liberties=2)
    assert classify_hunter_type(small, small, 1) == HunterType.SMALL_VS_SMALL
    report = evaluate_hunter_fight(small, small, shared=1)
    assert report.outcome == Outcome.SEKI
    assert report.seki_possible


def test_type6_four_vs_two_il_two_is_unsettled():
    # SL example 2: Black 4 vs White 2, IL=2 → Black kills / White seki.
    black = SideEyes(outside=2, eye_size=2, eye_liberties=2)
    white = SideEyes(outside=0, eye_size=2, eye_liberties=2)
    report = evaluate_hunter_fight(black, white, shared=2)
    assert report.hunter_type == HunterType.SMALL_VS_SMALL
    assert report.black_count == 4
    assert report.white_count == 4
    assert report.outcome == Outcome.UNSETTLED


def test_type6_underdog_still_short_dies():
    # SL example 3: Black 5 vs White 3, IL=1 → White still 4, White dead.
    black = SideEyes(outside=3, eye_size=2, eye_liberties=2)
    white = SideEyes(outside=1, eye_size=2, eye_liberties=2)
    report = evaluate_hunter_fight(black, white, shared=1)
    assert report.outcome == Outcome.BLACK_WIN
    assert report.winner == "black"


def test_type6_underdog_ahead_after_il_is_seki():
    black = SideEyes(outside=2, eye_size=2, eye_liberties=2)  # 4
    white = SideEyes(outside=0, eye_size=2, eye_liberties=2)  # 2
    report = evaluate_hunter_fight(black, white, shared=3)  # White 5 > 4
    assert report.outcome == Outcome.SEKI


def test_type4_same_size_big_eyes_equal_is_seki():
    black = SideEyes(outside=0, eye_size=4, eye_liberties=5)
    white = SideEyes(outside=0, eye_size=4, eye_liberties=5)
    assert classify_hunter_type(black, white, 2) == HunterType.BIG_VS_SAME_SIZE_BIG
    report = evaluate_hunter_fight(black, white, shared=2)
    assert report.outcome == Outcome.SEKI
    assert report.seki_possible


def test_type4_underdog_ahead_after_il_is_seki():
    # Same-size big eyes use the small-vs-small rule: underdog adds IL.
    black = SideEyes(outside=1, eye_size=4, eye_liberties=5)  # exclusive 6
    white = SideEyes(outside=0, eye_size=4, eye_liberties=5)  # exclusive 5
    report = evaluate_hunter_fight(black, white, shared=2)
    assert report.hunter_type == HunterType.BIG_VS_SAME_SIZE_BIG
    # White 5+2=7 > 6 → seki
    assert report.outcome == Outcome.SEKI


def test_type4_underdog_short_after_one_inside_dies():
    # Same-size big: favourite lives if underdog+IL is still short.
    white = SideEyes(outside=1, eye_size=4, eye_liberties=5)  # exclusive 6
    black = SideEyes(outside=0, eye_size=4, eye_liberties=4)  # exclusive 4, still big
    report = evaluate_hunter_fight(black, white, shared=1)
    assert report.hunter_type == HunterType.BIG_VS_SAME_SIZE_BIG
    # Black 4+1=5 < 6 → Black dead
    assert report.outcome == Outcome.WHITE_WIN


def test_type5_big_vs_small_seki_impossible():
    # SL big-vs-small example 1: Black 5 EL + 1 OL + 2 IL = 8 vs White 1 EL + 6 OL = 7.
    big = SideEyes(outside=1, eye_size=4, eye_liberties=5)
    small = SideEyes(outside=6, eye_size=1, eye_liberties=1)
    assert classify_hunter_type(big, small, 2) == HunterType.BIG_VS_SMALLER
    report = evaluate_hunter_fight(big, small, shared=2)
    assert report.black_count == 1 + 5 + 2
    assert report.white_count == 7
    assert report.outcome == Outcome.BLACK_WIN
    assert not report.seki_possible


def test_type5_equal_count_sente_kills():
    # Recast of SL 7 vs 7: big eye 5 EL + 2 IL vs small 1 EL + 6 OL.
    big = SideEyes(outside=0, eye_size=4, eye_liberties=5)
    small = SideEyes(outside=6, eye_size=1, eye_liberties=1)
    report = evaluate_hunter_fight(big, small, shared=2)
    assert report.hunter_type == HunterType.BIG_VS_SMALLER
    assert report.black_count == 7
    assert report.white_count == 7
    assert report.outcome == Outcome.UNSETTLED
    assert not report.seki_possible


def test_type5_bigger_eyespace_not_more_el():
    # Different-size big eyes: bigger size counts IL, even if almost filled.
    # Black 12-2=10 EL + 4 IL = 14 vs White 8-1=7 EL + 6 OL = 13 → White dead.
    black = SideEyes(outside=0, eye_size=6, eye_liberties=10)
    white = SideEyes(outside=6, eye_size=5, eye_liberties=7)
    assert classify_hunter_type(black, white, 4) == HunterType.BIG_VS_SMALLER
    report = evaluate_hunter_fight(black, white, shared=4)
    assert report.black_count == 14
    assert report.white_count == 13
    assert report.outcome == Outcome.BLACK_WIN
    assert not report.seki_possible


def test_type5_almost_filled_bigger_eye_still_gets_il():
    # SL: Black OL+EL+IL = 6 vs White OL+EL = 5, White dead.
    black = SideEyes(outside=1, eye_size=5, eye_liberties=4)
    white = SideEyes(outside=1, eye_size=4, eye_liberties=4)
    report = evaluate_hunter_fight(black, white, shared=1)
    assert report.hunter_type == HunterType.BIG_VS_SMALLER
    assert report.black_count == 6
    assert report.white_count == 5
    assert report.outcome == Outcome.BLACK_WIN


def test_negative_counts_rejected():
    with pytest.raises(ValueError):
        SideEyes(outside=-1)
    with pytest.raises(ValueError):
        classify_hunter_type(SideEyes(outside=1), SideEyes(outside=1), -1)
