"""Single exact-math entry point: board + target group → one report."""

from __future__ import annotations

import pytest

from exact_math.api import BENSON_UNAVAILABLE, analyze_group, analyze_position
from exact_math.board import BLACK, WHITE, Board
from exact_math.hunter_types import TYPE2_NOT_APPLICABLE


CLASSIC_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""

TWO_EYES = """
XXXXX
X.XXX
XX.XX
XXXXX
XXXXX
"""

TWO_EYES_WITH_WHITE = """
XXXXX
X.XXX
XX.XX
XXXXX
OOOO.
"""

ONE_POINT_EYE = """
XXXXX
X.XXX
XXXXX
XXXXX
OOOO.
"""

# Rectangular six in the corner, 0 outside liberties. Same SL diagram
# as tests/test_corner_eyeshapes_from_board.py.
RECT6_0_OL = """
..XO.
..XO.
..XO.
XXXO.
OOOO.
"""

# Enclosed no-eye race, IL=2, OL=0/0. Hunter type 2 seki; board seki.
ENCLOSED_IL2 = """
XXXXXX
XOOOOX
XX..XX
XXXXXX
XXXXXX
XXXXXX
"""

# Round 4 mixed-corridor Type 2 counterexample mixed_r3_35.
MIXED_R3_35 = """
XXXXXXX
XOOOOOX
XO....X
XXX.X.X
XXXXXXX
XXXXXXX
XXXXXXX
"""


def _seed(board: Board, color: int) -> tuple[int, int]:
    for point in board.points():
        if board.get(*point) == color:
            return point
    raise AssertionError(f"no stone of colour {color}")


def test_report_covers_benson_eyes_hunter_and_seki():
    report = analyze_group(CLASSIC_SEKI, (0, 0))
    assert report.color == BLACK
    assert report.color_name == "black"
    assert report.group
    assert report.opponent
    assert report.benson.available is False
    assert report.benson.alive is None
    assert "not implemented" in report.benson.reason
    assert report.eyes == ()
    assert report.kill_count is None
    assert report.hunter is not None
    assert report.hunter.hunter_type == 2
    assert report.seki.is_seki is True
    payload = report.as_dict()
    for key in (
        "benson",
        "topological_life",
        "eyes",
        "kill_count",
        "hunter",
        "seki",
    ):
        assert key in payload


def test_benson_is_documented_as_unavailable():
    report = analyze_group(TWO_EYES, (0, 0))
    assert report.benson.available is False
    assert report.benson.alive is None
    assert report.benson.reason == BENSON_UNAVAILABLE
    assert BENSON_UNAVAILABLE in report.notes


def test_two_eye_group_is_topologically_alive_not_benson():
    report = analyze_group(TWO_EYES, (0, 0))
    assert report.topological_life.alive is True
    assert len(report.eyes) == 2
    assert all(eye.size == 1 for eye in report.eyes)
    assert all(eye.status == "dead" for eye in report.eyes)
    assert all(eye.kill_count == 0 for eye in report.eyes)
    assert report.kill_count is None
    assert report.hunter is None
    assert report.seki.is_seki is False
    assert "each colour" in report.seki.reason


def test_one_point_eye_kill_count_is_zero():
    report = analyze_group(ONE_POINT_EYE, (0, 0))
    assert len(report.eyes) == 1
    eye = report.eyes[0]
    assert eye.name == "one-point eye"
    assert eye.status == "dead"
    assert eye.stones_to_kill == 0
    assert eye.kill_count == 0
    assert report.kill_count == 0
    assert report.topological_life.alive is False
    assert report.hunter is not None
    assert report.hunter.hunter_type == 3


def test_rectangular_six_in_the_corner_zero_ol_is_dead():
    report = analyze_group(RECT6_0_OL, (0, 2), seki_max_depth=10)
    assert len(report.eyes) == 1
    eye = report.eyes[0]
    assert eye.name == "rectangular six"
    assert eye.location == "corner"
    assert eye.outside_liberties == 0
    assert eye.status == "dead"
    assert eye.kill_count == 0
    assert report.kill_count == 0


def test_classic_two_liberty_seki_hunter_type_2_and_board_seki():
    report = analyze_group(CLASSIC_SEKI, (1, 1), seki_max_depth=10)
    assert report.color == WHITE
    assert report.hunter is not None
    assert report.hunter.hunter_type == 2
    assert report.hunter.applicable is True
    assert report.hunter.outcome == "seki"
    assert report.hunter.shared == 2
    assert report.seki.is_seki is True
    assert report.seki.fixed_point is True
    assert report.seki.outcome == "seki"


def test_enclosed_il2_race_is_type_2_seki():
    report = analyze_group(ENCLOSED_IL2, (0, 0), seki_max_depth=10)
    assert report.hunter is not None
    assert report.hunter.hunter_type == 2
    assert report.hunter.applicable is True
    assert report.hunter.outcome == "seki"
    assert report.seki.is_seki is True


def test_mixed_corridor_type2_guard_asks_for_board_search():
    report = analyze_group(MIXED_R3_35, (0, 0), seki_max_depth=16)
    assert report.hunter is not None
    assert report.hunter.hunter_type == 2
    assert report.hunter.applicable is False
    assert report.hunter.formula == TYPE2_NOT_APPLICABLE
    assert report.seki.is_seki is False
    assert report.seki.outcome == "black_win"


def test_ascii_and_board_inputs_agree():
    board = Board.from_ascii(CLASSIC_SEKI)
    from_ascii = analyze_group(CLASSIC_SEKI, (0, 0), seki_max_depth=10)
    from_board = analyze_group(board, (0, 0), seki_max_depth=10)
    assert from_ascii.seki.is_seki == from_board.seki.is_seki
    assert from_ascii.hunter is not None and from_board.hunter is not None
    assert from_ascii.hunter.outcome == from_board.hunter.outcome
    alias = analyze_position(board, (0, 0), seki_max_depth=10)
    assert alias.seki.is_seki is True


def test_explicit_opponent_matches_auto_detected_fight():
    board = Board.from_ascii(CLASSIC_SEKI)
    auto = analyze_group(board, (0, 0), seki_max_depth=10)
    explicit = analyze_group(
        board, (0, 0), opponent=(1, 1), seki_max_depth=10
    )
    assert auto.opponent == explicit.opponent
    assert auto.hunter is not None and explicit.hunter is not None
    assert auto.hunter.hunter_type == explicit.hunter.hunter_type
    assert auto.seki.is_seki == explicit.seki.is_seki


def test_two_eyes_with_idle_white_still_classifies_black_eyes():
    report = analyze_group(TWO_EYES_WITH_WHITE, (0, 0), seki_max_depth=8)
    assert report.topological_life.alive is True
    assert len(report.eyes) == 2
    # White on the last rank shares the edge with Black, so a fight is
    # found; the two Black eyes are still classified independently.
    assert report.eyes[0].size == 1


def test_empty_seed_is_rejected():
    with pytest.raises(ValueError, match="empty"):
        analyze_group(CLASSIC_SEKI, (2, 2))


def test_off_board_seed_is_rejected():
    with pytest.raises(ValueError, match="off the board"):
        analyze_group(CLASSIC_SEKI, (9, 9))


def test_same_colour_opponent_is_rejected():
    with pytest.raises(ValueError, match="opposite colour"):
        analyze_group(CLASSIC_SEKI, (0, 0), opponent=(0, 1))


def test_open_board_skips_unbounded_seki_search():
    open_board = """
XXXX.....
X..X.....
XXXX.....
.........
.........
....OOOO.
....O..O.
....OOOO.
.........
"""
    report = analyze_group(open_board, (0, 0), opponent=(5, 4))
    assert report.seki.unsettled is True
    assert "empty points" in report.seki.reason
    assert report.hunter is not None


def test_white_target_on_classic_seki():
    board = Board.from_ascii(CLASSIC_SEKI)
    report = analyze_group(board, _seed(board, WHITE), seki_max_depth=10)
    assert report.color == WHITE
    assert report.seki.is_seki is True
    assert report.hunter is not None
    assert report.hunter.hunter_type == 2
