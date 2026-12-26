"""API checks for ASCII boards, kill-count aggregation, and seed errors.

These sit beside the existing API suites. They do not re-open Worker L's
seki-search questions.
"""

from __future__ import annotations

import pytest

from exact_math.api import analyze_group
from exact_math.board import BLACK, WHITE, Board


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

STRAIGHT_THREE = """
XXXXX
X...X
XXXXX
XXXXX
OOOO.
"""


def test_ascii_and_board_inputs_agree_on_two_eye_life():
    from_ascii = analyze_group(TWO_EYES, (0, 0))
    from_board = analyze_group(Board.from_ascii(TWO_EYES), (0, 0))
    assert from_ascii.color == from_board.color == BLACK
    assert from_ascii.group == from_board.group
    assert from_ascii.topological_life.alive is True
    assert from_board.topological_life.alive is True
    assert from_ascii.kill_count is None
    assert from_board.kill_count is None
    assert len(from_ascii.eyes) == 2


def test_one_point_eye_kill_count_is_zero():
    report = analyze_group(ONE_POINT_EYE, (0, 0), seki_max_depth=8)
    assert len(report.eyes) == 1
    assert report.eyes[0].name == "one-point eye"
    assert report.eyes[0].stones_to_kill == 0
    assert report.kill_count == 0


def test_straight_three_kill_count_is_one():
    report = analyze_group(STRAIGHT_THREE, (0, 0), seki_max_depth=8)
    assert len(report.eyes) == 1
    assert report.eyes[0].size == 3
    assert report.kill_count == 1
    assert report.eyes[0].stones_to_kill == 1


def test_white_two_eye_target_reports_white_and_topological_life():
    diagram = """
OOOOO
O.OOO
OO.OO
OOOOO
XXXX.
"""
    report = analyze_group(diagram, (0, 0))
    assert report.color == WHITE
    assert report.color_name == "white"
    assert report.topological_life.alive is True
    assert report.kill_count is None


def test_off_board_seed_is_rejected():
    with pytest.raises(ValueError, match="off the board"):
        analyze_group(TWO_EYES, (9, 0))


def test_empty_seed_is_rejected():
    with pytest.raises(ValueError, match="empty"):
        analyze_group(TWO_EYES, (1, 1))


def test_same_colour_opponent_is_rejected():
    with pytest.raises(ValueError, match="opposite colour"):
        analyze_group(TWO_EYES_WITH_WHITE, (0, 0), opponent=(0, 1))


def test_two_eye_group_with_a_white_stone_has_no_single_kill_count():
    report = analyze_group(TWO_EYES_WITH_WHITE, (0, 0), seki_max_depth=8)
    assert report.kill_count is None
    assert report.topological_life.alive is True
    assert report.hunter is not None
    assert all(eye.kill_count == 0 for eye in report.eyes)
