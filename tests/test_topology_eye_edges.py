"""Topology edge cases around one-point eyes and Landman life.

These sit beside the two-headed-dragon suites. They cover occupied
points, mixed neighbours, corner and edge eyes, colour reversal, and
two disconnected one-eye groups.
"""

from exact_math.board import BLACK, WHITE, Board
from exact_math.topology import (
    classify_one_point_eye,
    diagonal_neighbors,
    instant_eye_real,
    is_one_point_eye,
    naive_diagonal_real_eye,
    one_point_eyes,
    path_connected,
    topological_life,
)


TWO_EYES = """
XXXXX
X.XXX
XX.XX
XXXXX
XXXXX
"""

WHITE_TWO_EYES = """
OOOOO
O.OOO
OO.OO
OOOOO
OOOOO
"""

CORNER_EYE = """
.XXXX
XXXXX
XXXXX
.....
.....
"""

EDGE_EYE = """
XXXXX
X.XXX
XXXXX
.....
.....
"""

MIXED_NEIGHBOUR = """
XXXXX
X.OXX
XXXXX
XXXXX
XXXXX
"""

TWO_ONE_EYE_GROUPS = """
XXXXX....
X.XXX....
XXXXX....
.........
.........
....XXXXX
....XX.XX
....XXXXX
....XXXXX
"""


def test_occupied_point_is_not_a_one_point_eye():
    board = Board.from_ascii(TWO_EYES)
    assert is_one_point_eye(board, (0, 0), BLACK) is False
    assert naive_diagonal_real_eye(board, (0, 0), BLACK) is False
    assert instant_eye_real(board, (0, 0), BLACK) is False


def test_mixed_orthogonal_neighbours_are_not_an_eye():
    board = Board.from_ascii(MIXED_NEIGHBOUR)
    assert is_one_point_eye(board, (1, 1), BLACK) is False
    assert (1, 1) not in one_point_eyes(board, BLACK)


def test_corner_one_point_eye_has_one_diagonal_and_is_real_when_owned():
    board = Board.from_ascii(CORNER_EYE)
    eye = (0, 0)
    assert diagonal_neighbors(0, 0, board.size) == [(1, 1)]
    assert is_one_point_eye(board, eye, BLACK)
    assert naive_diagonal_real_eye(board, eye, BLACK)
    assert instant_eye_real(board, eye, BLACK)
    report = classify_one_point_eye(board, eye, BLACK)
    assert report.naive_real and report.path_real
    assert report.notes == ()


def test_edge_one_point_eye_with_owned_diagonals_is_real():
    board = Board.from_ascii(EDGE_EYE)
    eye = (1, 1)
    assert is_one_point_eye(board, eye, BLACK)
    assert set(diagonal_neighbors(1, 1, board.size)) == {(0, 0), (0, 2), (2, 0), (2, 2)}
    assert naive_diagonal_real_eye(board, eye, BLACK)
    assert instant_eye_real(board, eye, BLACK)


def test_white_two_eye_group_is_topologically_alive():
    board = Board.from_ascii(WHITE_TWO_EYES)
    assert set(one_point_eyes(board, WHITE)) == {(1, 1), (2, 2)}
    assert topological_life(board, WHITE).alive is True
    assert topological_life(board, BLACK).alive is False
    assert one_point_eyes(board, BLACK) == ()


def test_empty_board_has_no_topological_life():
    life = topological_life(Board.empty(5), BLACK)
    assert life.alive is False
    assert life.one_point_eyes == ()
    assert life.reason == "need more than one one-point eye"
    assert life.groups == ()


def test_path_connected_is_false_when_the_start_is_not_the_owner():
    board = Board.from_ascii(TWO_EYES)
    assert path_connected(board, (1, 1), (0, 0), BLACK) is False


def test_two_disconnected_one_eye_groups_are_not_landman_alive():
    board = Board.from_ascii(TWO_ONE_EYE_GROUPS)
    eyes = one_point_eyes(board, BLACK)
    assert set(eyes) == {(1, 1), (6, 6)}
    life = topological_life(board, BLACK)
    assert life.alive is False
    assert all(not group.alive for group in life.groups)
    assert all(len(group.one_point_eyes) == 1 for group in life.groups if group.one_point_eyes)


def test_agreeing_real_eye_leaves_classify_notes_empty():
    board = Board.from_ascii(TWO_EYES)
    report = classify_one_point_eye(board, (1, 1), BLACK)
    assert report.naive_real and report.path_real
    assert report.notes == ()
    assert set(report.orthogonal) == {(0, 1), (1, 0), (1, 2), (2, 1)}
