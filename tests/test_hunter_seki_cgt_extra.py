"""Extra checks on Hunter type 2 thresholds, board seki, and Nakamura cooling."""

from exact_math.board import Board
from exact_math.cgt import cool, cool_by_two, game
from exact_math.hunter_types import HunterType, SideEyes, classify_hunter_type, evaluate_hunter_fight
from exact_math.libgame import Outcome
from exact_math.seki import detect_seki
from exact_math.semeai import evaluate_liberty_race


TWO_EYE_LIFE = """
XXXXX
X.XXX
XX.XX
XXXXX
XXXXX
"""

CLASSIC_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""


def test_type2_il4_seki_threshold_matches_liberty_game():
    # F = IL-1 = 3. Δ=2 → seki; Δ=3 → sente; Δ=4 → clean win.
    zero = SideEyes(outside=0)
    assert classify_hunter_type(zero, zero, 4) == HunterType.NO_EYE_AT_LEAST_TWO_INSIDE
    seki = evaluate_hunter_fight(zero, SideEyes(outside=2), 4)
    unsettled = evaluate_hunter_fight(zero, SideEyes(outside=3), 4)
    won = evaluate_hunter_fight(zero, SideEyes(outside=4), 4)
    assert seki.outcome == Outcome.SEKI
    assert unsettled.outcome == Outcome.UNSETTLED
    assert won.outcome == Outcome.WHITE_WIN
    assert evaluate_liberty_race(0, 2, 4).outcome == seki.outcome
    assert evaluate_liberty_race(0, 3, 4).outcome == unsettled.outcome
    assert evaluate_liberty_race(0, 4, 4).outcome == won.outcome


def test_two_eye_group_is_not_board_seki():
    board = Board.from_ascii(TWO_EYE_LIFE)
    report = detect_seki(board, max_depth=8)
    assert not report.is_seki


def test_classic_seki_still_detected_after_extra_coverage():
    board = Board.from_ascii(CLASSIC_SEKI)
    report = detect_seki(board, max_depth=10)
    assert report.is_seki
    assert report.fixed_point


def test_cooling_by_two_and_cooling_by_one_disagree_on_an_eight_zero_switch():
    # {8 | 0} cooled by 2 is the switch {6 | 2}, not the cooling-by-1 value.
    cooled_two = cool_by_two(game([8], [0]))
    cooled_one = cool(game([8], [0]), 1)
    assert cooled_two != cooled_one
    assert cool_by_two(game([4], [0])) == 2
