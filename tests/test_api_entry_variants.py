"""Extra checks on the single exact-math entry point.

These cases sit beside tests/test_api.py. They cover input rejection,
the 16-empty seki crop, Hunter types 1 and 3 through analyze_group,
and report notes that the first API suite did not assert.
"""

from __future__ import annotations

import pytest

from exact_math.api import SEKI_EMPTY_LIMIT, analyze_group, analyze_position
from exact_math.board import BLACK, EMPTY, WHITE, Board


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

ONE_POINT_EYE_WITH_WHITE = """
XXXXX
X.XXX
XXXXX
XXXXX
OOOO.
"""

# No-eye race with one shared liberty. Hunter type 1; sente decides.
TYPE1_IL1 = """
XXXXXX
XOOOOX
XX.XXX
XOOOOX
XXXXXX
XXXXXX
"""


def _empties(board: Board) -> int:
    return sum(board.get(*point) == EMPTY for point in board.points())


def _board_with_empty_count(empty_count: int) -> Board:
    """6x6 board with a black corner seed, a white opposite seed, and N empties."""
    size = 6
    board = Board.empty(size)
    reserved_empty = []
    for r in range(1, 5):
        for c in range(1, 5):
            reserved_empty.append((r, c))
    extra = [(2, 5), (3, 5), (4, 5), (1, 5)]
    empties = reserved_empty + extra
    assert empty_count <= len(empties)
    keep_empty = set(empties[:empty_count])
    white = (5, 5)
    for point in board.points():
        if point in keep_empty or point == white:
            continue
        board = board.with_cell(*point, BLACK)
    board = board.with_cell(*white, WHITE)
    return board


def test_non_board_input_is_rejected():
    with pytest.raises(TypeError, match="Board or an ASCII"):
        analyze_group(123, (0, 0))  # type: ignore[arg-type]


def test_empty_seed_collection_is_rejected():
    with pytest.raises(ValueError, match="empty"):
        analyze_group(CLASSIC_SEKI, [])


def test_mixed_colour_seeds_are_rejected():
    diagram = """
XOXO
OOOO
XXXX
....
"""
    with pytest.raises(ValueError, match="not colour"):
        analyze_group(diagram, [(0, 0), (0, 1)])


def test_multi_seed_target_collects_the_same_group():
    report = analyze_group(TWO_EYES, [(0, 0), (0, 1), (4, 4)])
    assert report.color == BLACK
    assert len(report.group) == 23
    assert report.topological_life.alive is True


def test_opponent_point_collection_matches_a_single_seed():
    board = Board.from_ascii(CLASSIC_SEKI)
    single = analyze_group(board, (0, 0), opponent=(1, 1), seki_max_depth=8)
    many = analyze_group(board, (0, 0), opponent=[(1, 1), (1, 2)], seki_max_depth=8)
    assert single.opponent == many.opponent
    assert single.seki.is_seki is True
    assert many.seki.is_seki is True


def test_white_to_move_keeps_classic_seki():
    report = analyze_group(CLASSIC_SEKI, (0, 0), to_move="white", seki_max_depth=8)
    assert report.seki.is_seki is True
    assert report.hunter is not None
    assert report.hunter.outcome == "seki"


def test_type1_one_shared_liberty_is_reported_through_the_api():
    report = analyze_group(TYPE1_IL1, (0, 0), seki_max_depth=8)
    assert report.hunter is not None
    assert report.hunter.hunter_type == 1
    assert report.hunter.shared == 1
    assert report.hunter.applicable is True
    assert report.hunter.outcome == "unsettled"
    assert report.seki.is_seki is False
    assert report.seki.outcome == "unsettled"


def test_one_eye_versus_no_eye_is_hunter_type_3_through_the_api():
    report = analyze_group(ONE_POINT_EYE_WITH_WHITE, (0, 0), seki_max_depth=8)
    assert report.hunter is not None
    assert report.hunter.hunter_type == 3
    assert report.hunter.outcome == "black_win"
    assert report.hunter.seki_possible is False
    assert report.eyes[0].name == "one-point eye"


def test_sixteen_empties_still_run_local_seki_search():
    board = _board_with_empty_count(SEKI_EMPTY_LIMIT)
    assert _empties(board) == 16
    report = analyze_group(board, (0, 0), opponent=(5, 5), seki_max_depth=4)
    assert "empty points" not in report.seki.reason
    assert report.hunter is not None


def test_seventeen_empties_skip_local_seki_search():
    board = _board_with_empty_count(SEKI_EMPTY_LIMIT + 1)
    assert _empties(board) == 17
    report = analyze_group(board, (0, 0), opponent=(5, 5), seki_max_depth=4)
    assert report.seki.unsettled is True
    assert report.seki.is_seki is False
    assert "17 empty points" in report.seki.reason
    assert "limited to 16 empties" in report.seki.reason
    assert any("empty points" in note for note in report.notes)


def test_no_opponent_notes_skip_hunter_and_seki_fight():
    report = analyze_group(TWO_EYES, (0, 0))
    assert report.hunter is None
    assert report.opponent is None
    assert any("no opposing group found" in note for note in report.notes)
    assert all("no enclosed eyespace" not in note for note in report.notes)


def test_classic_seki_notes_that_the_target_has_no_enclosed_eyespace():
    report = analyze_group(CLASSIC_SEKI, (0, 0), seki_max_depth=8)
    assert report.eyes == ()
    assert any("no enclosed eyespace" in note for note in report.notes)


def test_as_dict_nests_benson_hunter_and_seki_fields():
    payload = analyze_group(CLASSIC_SEKI, (0, 0), seki_max_depth=8).as_dict()
    assert payload["benson"]["available"] is False
    assert payload["benson"]["alive"] is None
    assert payload["hunter"]["hunter_type"] == 2
    assert payload["seki"]["is_seki"] is True
    assert payload["color_name"] == "black"


def test_analyze_position_forwards_to_move_and_depth():
    report = analyze_position(
        CLASSIC_SEKI, (1, 1), to_move="white", seki_max_depth=8
    )
    assert report.color == WHITE
    assert report.seki.is_seki is True
