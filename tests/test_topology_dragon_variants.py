"""Two-headed dragon variants from Sensei's Library.

Example 1 is already in test_topology.py. These cases cover Example 2
(corner dragon), Example 4 (multi-headed), colour reversal, 180-degree
rotation, and a cut ring that loses Landman life.
"""

from exact_math.board import BLACK, WHITE, Board
from exact_math.topology import (
    classify_one_point_eye,
    diagonal_neighbors,
    instant_eye_real,
    naive_diagonal_real_eye,
    one_point_eyes,
    topological_life,
)


def square_board(diagram: str) -> Board:
    rows = [row.strip() for row in diagram.strip("\n").splitlines() if row.strip()]
    size = max(len(rows), max(len(row) for row in rows))
    padded = [row.ljust(size, ".") for row in rows]
    while len(padded) < size:
        padded.append("." * size)
    return Board.from_ascii("\n".join(padded))


TWO_HEADED_DRAGON = """
.OOO....
OXXOOOO.
OX.XXXOO
OXXOOXXO
OXOO.OXO
OXO.OOXO
OXXOOXXO
OOXXX.XO
.OOOOXXO
....OOO.
"""

# Two-Headed Dragon Example 2: corner ring. Black eyes at (0,0) and (1,4).
EXAMPLE_2_CORNER_DRAGON = """
.XXXXOO
XOOX.XO
XO.OXXO
XOO.OXO
XXOOOXO
OXXXXXO
OOOOOOO
"""

# Two-Headed Dragon Example 4. Black has four 1-point eyes; one of them
# fails the path test. White, the inner group, still has two path-real eyes.
EXAMPLE_4_MULTI_HEADED = """
......X.XXXXX..
.......XOOOOOX.
......XXOXXXOXX
....XXOOOX.XOOX
....XO.OX.XO.OX
....XOOX.XOOOXX
....XXOXXXOXX..
.....XOOOOOX...
......XXXXX.X..
"""


def _swap_colours(diagram: str) -> str:
    return (
        diagram.replace("X", "Y").replace("O", "X").replace("Y", "O")
    )


def test_example_2_corner_dragon_eyes_fail_naive_and_pass_path():
    board = square_board(EXAMPLE_2_CORNER_DRAGON)
    eyes = one_point_eyes(board, BLACK)
    assert set(eyes) == {(0, 0), (1, 4)}
    for eye in eyes:
        report = classify_one_point_eye(board, eye, BLACK)
        assert not report.naive_real
        assert report.path_real
        assert report.notes
    corner = (0, 0)
    diags = diagonal_neighbors(*corner, board.size)
    owned = sum(1 for p in diags if board.get(*p) == BLACK)
    assert owned < len(diags)
    assert topological_life(board, BLACK).alive
    # The enclosed White group is the living opponent the dragon rings.
    assert set(one_point_eyes(board, WHITE)) == {(2, 2), (3, 3)}
    assert topological_life(board, WHITE).alive


def test_example_4_multi_headed_dragon_is_topologically_alive():
    board = square_board(EXAMPLE_4_MULTI_HEADED)
    eyes = one_point_eyes(board, BLACK)
    assert set(eyes) == {(0, 7), (3, 10), (4, 9), (5, 8)}
    path_real = [eye for eye in eyes if instant_eye_real(board, eye, BLACK)]
    path_false = [eye for eye in eyes if not instant_eye_real(board, eye, BLACK)]
    assert set(path_real) == {(0, 7), (3, 10), (5, 8)}
    assert path_false == [(4, 9)]
    for eye in eyes:
        assert not naive_diagonal_real_eye(board, eye, BLACK)
    life = topological_life(board, BLACK)
    assert life.alive
    assert set(one_point_eyes(board, WHITE)) == {(4, 6), (4, 12)}
    assert topological_life(board, WHITE).alive


def test_colour_reversed_example_1_is_still_a_white_dragon():
    board = square_board(_swap_colours(TWO_HEADED_DRAGON))
    eyes = one_point_eyes(board, WHITE)
    assert set(eyes) == {(2, 2), (7, 5)}
    for eye in eyes:
        report = classify_one_point_eye(board, eye, WHITE)
        assert not report.naive_real
        assert report.path_real
    assert topological_life(board, WHITE).alive


def test_rotated_example_1_keeps_the_naive_blind_spot():
    original = square_board(TWO_HEADED_DRAGON)
    rows = original.ascii().splitlines()
    rotated = Board.from_ascii("\n".join(row[::-1] for row in rows[::-1]))
    eyes = one_point_eyes(rotated, BLACK)
    assert set(eyes) == {(2, 4), (7, 7)}
    for eye in eyes:
        report = classify_one_point_eye(rotated, eye, BLACK)
        assert not report.naive_real
        assert report.path_real
        owned = sum(
            1 for p in diagonal_neighbors(*eye, rotated.size) if rotated.get(*p) == BLACK
        )
        assert owned == 2
    assert topological_life(rotated, BLACK).alive


def test_cutting_the_ring_can_destroy_one_dragon_eye():
    board = square_board(TWO_HEADED_DRAGON).with_cell(2, 3, 0)
    eyes = one_point_eyes(board, BLACK)
    assert eyes == ((7, 5),)
    life = topological_life(board, BLACK)
    assert not life.alive
    assert life.reason == "need more than one one-point eye"


def test_cutting_a_connector_leaves_two_eyes_but_a_chain_reaches_only_one():
    board = square_board(TWO_HEADED_DRAGON).with_cell(3, 1, 0)
    eyes = one_point_eyes(board, BLACK)
    assert set(eyes) == {(2, 2), (7, 5)}
    life = topological_life(board, BLACK)
    assert not life.alive
    assert life.reason == "a chain reaches only one one-point eye"
