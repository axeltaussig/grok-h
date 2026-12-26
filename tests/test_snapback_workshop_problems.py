"""Sensei's Library Snapback Workshop problems 3 and 10.

These diagrams are snapbacks, not kos: after the capture the capturing
stones have one liberty, and the opponent retakes at once. Immediate
recapture is legal on this board. The tests do not require a ko-recapture
ban in `Board.play`.
"""

from exact_math.board import BLACK, WHITE, Board


# 2009 Snapback Problem 3 (Hikaru no Go / Umezawa), top-edge crop padded to 11×11.
# Black throws in twice; White is left in atari.
PROBLEM_3 = """
...X.XOOOOX
..XOOO.X.OX
...XXXOOOOX
......XXXXX
...........
...........
...........
...........
...........
...........
...........
"""

# 2009 Snapback Problem 10, padded to 10×10.
# Numbered stones on the dump diagram: White 1 at (1,3), Black 2 at (1,2).
PROBLEM_10 = """
....XXO...
..XOXO.O..
...XOO....
...X......
.X.XOO....
...XXO....
...XOXO...
..X.O.....
....O.....
..X.......
"""


def _count(board: Board, color: int) -> int:
    return sum(1 for point in board.points() if board.get(*point) == color)


def test_problem_3_two_throw_ins_leave_white_in_atari():
    board = Board.from_ascii(PROBLEM_3)
    first_throw = board.play(1, 6, BLACK)
    assert first_throw is not None
    group, liberties = first_throw.group_and_liberties(1, 6)
    assert group == frozenset({(1, 6), (1, 7)})
    assert liberties == frozenset({(1, 8)})

    first_take = first_throw.play(1, 8, WHITE)
    assert first_take is not None
    assert first_take.get(1, 6) == 0
    assert first_take.get(1, 7) == 0

    second_throw = first_take.play(1, 6, BLACK)
    assert second_throw is not None
    group, liberties = second_throw.group_and_liberties(1, 6)
    assert liberties == frozenset({(1, 7)})

    second_take = second_throw.play(1, 7, WHITE)
    assert second_take is not None
    assert second_take.get(1, 6) == 0
    whites, white_liberties = second_take.group_and_liberties(1, 7)
    assert (0, 6) in whites
    assert white_liberties == frozenset({(1, 6)})


def test_problem_10_direct_capture_of_three_is_not_the_snapback():
    board = Board.from_ascii(PROBLEM_10)
    taken = board.play(0, 3, WHITE)
    assert taken is not None
    assert _count(board, BLACK) - _count(taken, BLACK) == 3
    group, liberties = taken.group_and_liberties(0, 3)
    assert group == frozenset({(0, 3), (1, 3)})
    assert liberties == frozenset({(0, 2), (0, 4), (1, 4)})


def test_problem_10_white_snapback_retakes_four_black_stones():
    board = Board.from_ascii(PROBLEM_10)
    prepared = board.play(0, 2, WHITE)
    assert prepared is not None
    taken = prepared.play(0, 3, BLACK)
    assert taken is not None
    assert taken.get(1, 3) == 0
    group, liberties = taken.group_and_liberties(0, 3)
    assert (0, 4) in group and (0, 5) in group
    assert liberties == frozenset({(1, 3)})

    recapture = taken.play(1, 3, WHITE)
    assert recapture is not None
    assert recapture.get(0, 3) == 0
    assert recapture.get(0, 4) == 0
    assert recapture.get(0, 5) == 0
    assert recapture.get(1, 4) == 0
    assert recapture.cells != board.cells
    assert recapture.cells != prepared.cells
