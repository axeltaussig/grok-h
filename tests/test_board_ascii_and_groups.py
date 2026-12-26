"""Board ASCII parsing, groups, and empty-region helpers."""

import pytest

from exact_math.board import BLACK, EMPTY, WHITE, Board, empty_region, surrounding_colors


def test_from_ascii_accepts_x_o_and_b_w_glyphs():
    board = Board.from_ascii(
        """
B.W
.X.
O.o
"""
    )
    assert board.size == 3
    assert board.get(0, 0) == BLACK
    assert board.get(0, 2) == WHITE
    assert board.get(1, 1) == BLACK
    assert board.get(2, 0) == WHITE
    assert board.get(2, 2) == WHITE


def test_from_ascii_rejects_non_square_and_unknown_glyphs():
    with pytest.raises(ValueError, match="square"):
        Board.from_ascii("...\n..")
    with pytest.raises(ValueError, match="unknown diagram character"):
        Board.from_ascii("..Z\n...\n...")


def test_ascii_round_trip_uses_x_o_and_dot():
    board = Board.from_ascii(
        """
X.O
.X.
O.X
"""
    )
    assert board.ascii() == "X.O\n.X.\nO.X"
    assert Board.from_ascii(board.ascii()).cells == board.cells


def test_connected_stones_share_one_group_and_liberties():
    board = Board.from_ascii(
        """
.X.
XX.
...
"""
    )
    group, liberties = board.group_and_liberties(0, 1)
    assert group == frozenset({(0, 1), (1, 0), (1, 1)})
    assert (0, 0) in liberties
    assert (1, 2) in liberties
    groups = board.groups(BLACK)
    assert len(groups) == 1
    assert groups[0][0] == group


def test_empty_region_and_surrounding_colors_on_a_one_point_eye():
    board = Board.from_ascii(
        """
XXX
X.X
XXX
"""
    )
    region = empty_region(board, (1, 1))
    assert region == frozenset({(1, 1)})
    assert surrounding_colors(board, region) == {BLACK}
    assert empty_region(board, (0, 0)) == frozenset()
