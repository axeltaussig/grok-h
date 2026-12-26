"""Hunter Type 2 validity guard: domain, skip rules, and unguarded contrast.

The Type 2 formula stays unchanged. The guard refuses mixed-corridor
geometry and leaves Type 1 / Type 3 comparisons applicable. Count-only
`evaluate_hunter_fight` still returns a Type 2 verdict on mixed boards.
"""

from exact_math.board import Board
from exact_math.board_liberties import find_fighting_race, hunter_counts
from exact_math.hunter_types import (
    TYPE2_NOT_APPLICABLE,
    HunterType,
    SideEyes,
    check_type2_liberty_partition,
    classify_hunter_type,
    evaluate_hunter_fight,
    evaluate_hunter_fight_guarded,
)
from exact_math.libgame import Outcome


CLASSIC_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""

ENCLOSED_IL2 = """
XXXXXX
XOOOOX
XX..XX
XXXXXX
XXXXXX
XXXXXX
"""

MIXED_R3_35 = """
XXXXXXX
XOOOOOX
XO....X
XXX.X.X
XXXXXXX
XXXXXXX
XXXXXXX
"""

CLEAN_EXCLUSIVE_OUTSIDE = """
XXXXX.
XOOOO.
XX..X.
XXXXX.
XXXXX.
XXXXX.
"""


def _race(diagram: str):
    board = Board.from_ascii(diagram)
    race = find_fighting_race(board)
    assert race is not None
    black_counts, white_counts, shared = hunter_counts(race)
    return board, race, SideEyes(**black_counts), SideEyes(**white_counts), shared


def test_classic_enclosed_seki_partition_is_clean():
    board, race, black, white, shared = _race(CLASSIC_SEKI)
    validity = check_type2_liberty_partition(
        board,
        race.black.outside_points | race.black.eye_points,
        race.white.outside_points | race.white.eye_points,
        race.shared_points,
    )
    assert classify_hunter_type(black, white, shared) == HunterType.NO_EYE_AT_LEAST_TWO_INSIDE
    assert validity.applicable is True
    assert "separate regions" in validity.reason
    guarded = evaluate_hunter_fight_guarded(
        black,
        white,
        shared,
        board=board,
        black_exclusive_points=race.black.outside_points | race.black.eye_points,
        white_exclusive_points=race.white.outside_points | race.white.eye_points,
        shared_points=race.shared_points,
    )
    assert guarded.applicable is True
    assert guarded.outcome == Outcome.SEKI
    assert guarded.formula != TYPE2_NOT_APPLICABLE


def test_enclosed_il2_race_stays_applicable():
    board, race, black, white, shared = _race(ENCLOSED_IL2)
    guarded = evaluate_hunter_fight_guarded(
        black,
        white,
        shared,
        board=board,
        black_exclusive_points=race.black.outside_points | race.black.eye_points,
        white_exclusive_points=race.white.outside_points | race.white.eye_points,
        shared_points=race.shared_points,
    )
    assert guarded.applicable is True
    assert guarded.outcome == Outcome.SEKI


def test_clean_exclusive_outside_liberties_stay_applicable():
    board, race, black, white, shared = _race(CLEAN_EXCLUSIVE_OUTSIDE)
    validity = check_type2_liberty_partition(
        board,
        race.black.outside_points | race.black.eye_points,
        race.white.outside_points | race.white.eye_points,
        race.shared_points,
    )
    assert validity.applicable is True
    guarded = evaluate_hunter_fight_guarded(
        black,
        white,
        shared,
        board=board,
        black_exclusive_points=race.black.outside_points | race.black.eye_points,
        white_exclusive_points=race.white.outside_points | race.white.eye_points,
        shared_points=race.shared_points,
    )
    assert guarded.applicable is True


def test_mixed_corridor_guard_refuses_type2_and_asks_for_board_search():
    board, race, black, white, shared = _race(MIXED_R3_35)
    validity = check_type2_liberty_partition(
        board,
        race.black.outside_points | race.black.eye_points,
        race.white.outside_points | race.white.eye_points,
        race.shared_points,
    )
    assert validity.applicable is False
    assert validity.mixed_regions
    guarded = evaluate_hunter_fight_guarded(
        black,
        white,
        shared,
        board=board,
        black_exclusive_points=race.black.outside_points | race.black.eye_points,
        white_exclusive_points=race.white.outside_points | race.white.eye_points,
        shared_points=race.shared_points,
    )
    assert guarded.hunter_type == HunterType.NO_EYE_AT_LEAST_TWO_INSIDE
    assert guarded.applicable is False
    assert guarded.formula == TYPE2_NOT_APPLICABLE
    assert guarded.outcome == Outcome.UNSETTLED
    assert "corridor" in guarded.validity_reason


def test_unguarded_type2_still_returns_a_verdict_on_the_mixed_board():
    board, race, black, white, shared = _race(MIXED_R3_35)
    unguarded = evaluate_hunter_fight(black, white, shared)
    assert unguarded.applicable is True
    assert unguarded.formula != TYPE2_NOT_APPLICABLE
    assert unguarded.outcome == Outcome.SEKI
    guarded = evaluate_hunter_fight_guarded(
        black,
        white,
        shared,
        board=board,
        black_exclusive_points=race.black.outside_points | race.black.eye_points,
        white_exclusive_points=race.white.outside_points | race.white.eye_points,
        shared_points=race.shared_points,
    )
    assert guarded.applicable is False


def test_type3_counts_skip_the_mixed_partition_check():
    board = Board.from_ascii(MIXED_R3_35)
    small = SideEyes(outside=1, eye_size=2, eye_liberties=2)
    none = SideEyes(outside=3)
    guarded = evaluate_hunter_fight_guarded(
        small,
        none,
        2,
        board=board,
        black_exclusive_points=[(2, 2), (2, 4)],
        white_exclusive_points=[(2, 3)],
        shared_points=[(2, 2)],
    )
    assert guarded.hunter_type == HunterType.ONE_EYE_VS_NO_EYE
    assert guarded.applicable is True
    assert guarded.formula != TYPE2_NOT_APPLICABLE
    assert guarded.seki_possible is False


def test_type1_counts_skip_the_mixed_partition_check():
    board = Board.from_ascii(MIXED_R3_35)
    black = SideEyes(outside=4)
    white = SideEyes(outside=4)
    guarded = evaluate_hunter_fight_guarded(
        black,
        white,
        1,
        board=board,
        black_exclusive_points=[(2, 2)],
        white_exclusive_points=[(2, 3)],
        shared_points=[(2, 2)],
    )
    assert guarded.hunter_type == HunterType.NO_EYE_AT_MOST_ONE_INSIDE
    assert guarded.applicable is True
    assert guarded.outcome == Outcome.UNSETTLED
    assert guarded.seki_possible is False


def test_type2_guard_does_not_run_when_shared_liberties_are_at_most_one():
    board = Board.from_ascii(CLASSIC_SEKI)
    black = SideEyes(outside=2)
    white = SideEyes(outside=2)
    guarded = evaluate_hunter_fight_guarded(
        black,
        white,
        1,
        board=board,
        black_exclusive_points=[(2, 2)],
        white_exclusive_points=[(2, 3)],
        shared_points=[(2, 2)],
    )
    assert classify_hunter_type(black, white, 1) == HunterType.NO_EYE_AT_MOST_ONE_INSIDE
    assert guarded.applicable is True
