"""Capturing-race entry points: plain liberty search and Nakamura cooling.

`evaluate_capturing_race` had no dedicated suite. Integer exclusive
liberties go through the liberty-game search. Non-integer exclusives
use cooling by 2. These tests record current outcomes, including one
disagreement with Hunter type 6.
"""

from __future__ import annotations

from fractions import Fraction

from exact_math.cgt import game
from exact_math.eyes import classify_points
from exact_math.hunter_types import SideEyes, evaluate_hunter_fight
from exact_math.libgame import Outcome
from exact_math.semeai import SideSpec, evaluate_capturing_race, evaluate_liberty_race


def test_integer_exclusives_use_the_liberty_game_search():
    result = evaluate_capturing_race(SideSpec(0), SideSpec(0, name="white"), 2)
    assert result.method == "muller-liberty-game"
    assert result.outcome == Outcome.SEKI
    assert result.winner is None
    assert "classic Δ≥F is not the decision procedure" in result.notes


def test_plain_diagrams_5_6_7_still_match_the_liberty_race_helper():
    seki = evaluate_capturing_race(SideSpec(0), SideSpec(0, name="white"), 2)
    unsettled = evaluate_capturing_race(SideSpec(0), SideSpec(1, name="white"), 2)
    white_win = evaluate_capturing_race(SideSpec(0), SideSpec(2, name="white"), 2)
    assert seki.outcome == Outcome.SEKI
    assert unsettled.outcome == Outcome.UNSETTLED
    assert white_win.outcome == Outcome.WHITE_WIN
    assert white_win.winner == "white"


def test_equal_exclusives_and_no_shared_liberties_are_unsettled():
    result = evaluate_capturing_race(SideSpec(4), SideSpec(4, name="white"), 0)
    assert result.outcome == Outcome.UNSETTLED
    assert result.f_value == 0


def test_white_ahead_by_one_with_one_shared_liberty_wins():
    result = evaluate_capturing_race(SideSpec(4), SideSpec(5, name="white"), 1)
    assert result.outcome == Outcome.WHITE_WIN
    assert result.winner == "white"


def test_three_eye_liberties_beat_a_no_eye_group_with_one_shared_liberty():
    result = evaluate_capturing_race(
        SideSpec(0, eye_liberties=3), SideSpec(0, name="white"), 1
    )
    assert result.outcome == Outcome.BLACK_WIN
    assert result.winner == "black"


def test_straight_three_classification_feeds_the_liberty_game():
    eye = classify_points([(0, 0), (0, 1), (0, 2)])
    assert eye.name == "straight three"
    assert eye.effective_liberties == 3
    result = evaluate_capturing_race(
        SideSpec(1, eye=eye), SideSpec(2, name="white"), 0
    )
    assert result.method == "muller-liberty-game"
    assert result.outcome == Outcome.BLACK_WIN


def test_white_to_move_keeps_the_two_shared_liberty_seki():
    result = evaluate_capturing_race(
        SideSpec(0), SideSpec(0, name="white"), 2, to_move="white"
    )
    assert result.outcome == Outcome.SEKI


def test_non_integer_exclusives_use_nakamura_cooling():
    result = evaluate_capturing_race(
        SideSpec(Fraction(1, 2)), SideSpec(0, name="white"), 1
    )
    assert result.method == "nakamura-cooling-by-2"
    assert result.outcome == Outcome.BLACK_WIN
    assert result.winner == "black"
    assert result.cooled_black == Fraction(1, 2)


def test_game_valued_exclusive_is_cooled_before_comparison():
    switch = game(left=[2], right=[0])
    result = evaluate_capturing_race(SideSpec(switch), SideSpec(0, name="white"), 1)
    assert result.method == "nakamura-cooling-by-2"
    assert result.cooled_black == 1
    assert result.outcome == Outcome.BLACK_WIN


def test_equal_small_eyes_with_one_shared_liberty_disagree_with_hunter_type_6():
    """Current liberty-game search calls this unsettled; Hunter type 6 calls seki.

    Sensei's Library type 6: equal small eyes and one inside liberty is seki.
    This test records the current disagreement. seki.py and hunter_types.py
    were not edited.
    """
    race = evaluate_liberty_race(0, 0, 1, black_eye=2, white_eye=2)
    hunter = evaluate_hunter_fight(
        SideEyes(outside=0, eye_size=2, eye_liberties=2),
        SideEyes(outside=0, eye_size=2, eye_liberties=2),
        1,
    )
    assert race.outcome == Outcome.UNSETTLED
    assert hunter.outcome == Outcome.SEKI


def test_equal_small_eyes_with_two_shared_liberties_agree_on_seki():
    race = evaluate_liberty_race(0, 0, 2, black_eye=2, white_eye=2)
    hunter = evaluate_hunter_fight(
        SideEyes(outside=0, eye_size=2, eye_liberties=2),
        SideEyes(outside=0, eye_size=2, eye_liberties=2),
        2,
    )
    assert race.outcome == Outcome.SEKI
    assert hunter.outcome == Outcome.SEKI


def test_zero_liberties_on_both_sides_currently_reports_seki():
    """Both sides start with no liberties. The liberty game has no capture

    branch for a mutual zero, so two passes currently classify the race
    as seki. Recorded rather than rewritten.
    """
    result = evaluate_liberty_race(0, 0, 0)
    assert result.outcome == Outcome.SEKI
