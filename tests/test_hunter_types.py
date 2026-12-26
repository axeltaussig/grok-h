from exact_math.hunter_types import (
    HunterType,
    SideEyes,
    classify_hunter_type,
    evaluate_hunter_fight,
)
from exact_math.libgame import Outcome


def test_type1_equal_outside_sente_kills():
    black = SideEyes(outside=4)
    white = SideEyes(outside=4)
    assert classify_hunter_type(black, white, shared=1) == HunterType.NO_EYE_AT_MOST_ONE_INSIDE
    report = evaluate_hunter_fight(black, white, shared=1, to_move="black")
    assert report.outcome == Outcome.BLACK_WIN
    assert not report.seki_possible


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


def test_type3_eye_vs_no_eye_seki_impossible():
    # Eye side OL+EL+IL vs no-eye OL. Example: 5 vs 4, eye side already wins.
    eye = SideEyes(outside=1, eye_size=1, eye_liberties=1)
    no_eye = SideEyes(outside=4)
    assert classify_hunter_type(eye, no_eye, shared=3) == HunterType.ONE_EYE_VS_NO_EYE
    report = evaluate_hunter_fight(eye, no_eye, shared=3)
    assert report.black_count == 1 + 1 + 3
    assert report.white_count == 4
    assert report.outcome == Outcome.BLACK_WIN
    assert not report.seki_possible


def test_type3_equal_count_sente_kills():
    eye = SideEyes(outside=0, eye_size=1, eye_liberties=1)
    no_eye = SideEyes(outside=3)
    report = evaluate_hunter_fight(eye, no_eye, shared=2, to_move="white")
    assert report.black_count == report.white_count == 3
    assert report.outcome == Outcome.WHITE_WIN
    assert report.winner == "white"


def test_type6_equal_small_eyes_one_inside_is_seki():
    # SL example 1: both 2 EL, 0 OL, IL=1 → seki.
    small = SideEyes(outside=0, eye_size=2, eye_liberties=2)
    assert classify_hunter_type(small, small, 1) == HunterType.SMALL_VS_SMALL
    report = evaluate_hunter_fight(small, small, shared=1)
    assert report.outcome == Outcome.SEKI
    assert report.seki_possible


def test_type6_four_vs_two_il_two_is_unsettled():
    # SL example 2: Black 4 vs White 2, IL=2 → sente (Black kills / White seki).
    black = SideEyes(outside=2, eye_size=2, eye_liberties=2)
    white = SideEyes(outside=0, eye_size=2, eye_liberties=2)
    report = evaluate_hunter_fight(black, white, shared=2)
    assert report.hunter_type == HunterType.SMALL_VS_SMALL
    assert report.outcome == Outcome.UNSETTLED


def test_type4_same_size_big_eyes_use_small_vs_small_rule():
    # SL same-size big: Black OL+EL=4, White=3, IL=2 → White seki.
    black = SideEyes(outside=0, eye_size=4, eye_liberties=4)
    white = SideEyes(outside=0, eye_size=4, eye_liberties=3)
    assert classify_hunter_type(black, white, 2) == HunterType.BIG_VS_SAME_SIZE_BIG
    report = evaluate_hunter_fight(black, white, shared=2)
    assert report.outcome == Outcome.SEKI


def test_type5_big_vs_small_seki_impossible():
    # Bigger eye counts IL. 8 vs 7, small-eye side dead even with sente.
    big = SideEyes(outside=1, eye_size=4, eye_liberties=5)
    small = SideEyes(outside=6, eye_size=1, eye_liberties=1)
    assert classify_hunter_type(big, small, 2) == HunterType.BIG_VS_SMALLER
    report = evaluate_hunter_fight(big, small, shared=2)
    assert report.black_count == 1 + 5 + 2
    assert report.white_count == 7
    assert report.outcome == Outcome.BLACK_WIN
    assert not report.seki_possible
