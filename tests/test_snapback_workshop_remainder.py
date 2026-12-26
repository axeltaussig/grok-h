"""Sensei's Library Snapback Workshop remainder: problems 24, 26, 36,
Double snapback, and Move one space further with snapback.

These diagrams are snapbacks: after the capture the capturing stones have
one liberty, and the opponent retakes at once. Immediate recapture is
legal on this board. The tests do not require a ko-recapture ban in
`Board.play`.
"""

from exact_math.board import BLACK, WHITE, Board


# 2009 Snapback Problem 24, already a 9×9 corner crop.
PROBLEM_24 = """
.........
.OOXXXO..
.XOOXO.O.
OOXXOO...
XXX......
.........
.........
..X......
.........
"""

# 2009 Snapback Problem 26, padded to 9×9.
PROBLEM_26 = """
...O.....
.OX......
.XOOOX.X.
.XXOXX...
.OOXX....
...O.....
.........
.........
.........
"""

# 2009 Snapback Problem 36, columns 4–14 padded to 11×11.
PROBLEM_36 = """
...OXX.X...
..XOOO..X..
..XO..OOX..
..X.OXOX...
...XXOOX...
.....XXX...
...........
...........
...........
...........
...........
"""

# 2009 Double snapback canonical diagram, rows 5–13 / cols 4–12.
DOUBLE_SNAPBACK = """
.........
....XXXXX
.XXXXOOOX
.XOOOX.OX
.XO.XOOOX
.XOOOXXXX
.XXXXX...
.........
.........
"""

# 2009 Move one space further, rows 12–18 / cols 12–18.
MOVE_ONE_SPACE = """
.......
.......
....XXX
.XXXXOO
.XOOOX.
.XO.OO.
.XOOO..
"""


def _count(board: Board, color: int) -> int:
    return sum(1 for point in board.points() if board.get(*point) == color)


def test_problem_24_white_capture_at_a_is_snapback_of_three():
    board = Board.from_ascii(PROBLEM_24)
    whites, liberties = board.group_and_liberties(1, 1)
    assert whites == frozenset({(1, 1), (1, 2), (2, 2), (2, 3)})
    assert liberties == frozenset({(0, 1), (0, 2), (1, 0)})

    prepared = board.play(1, 0, BLACK)
    assert prepared is not None
    _, liberties = prepared.group_and_liberties(1, 1)
    assert liberties == frozenset({(0, 1), (0, 2)})

    taken = prepared.play(2, 0, WHITE)
    assert taken is not None
    assert taken.get(2, 1) == 0
    group, liberties = taken.group_and_liberties(2, 0)
    assert group == frozenset({(2, 0), (3, 0), (3, 1)})
    assert liberties == frozenset({(2, 1)})

    recapture = taken.play(2, 1, BLACK)
    assert recapture is not None
    assert recapture.get(2, 0) == 0
    assert recapture.get(3, 0) == 0
    assert recapture.get(3, 1) == 0
    assert _count(taken, WHITE) - _count(recapture, WHITE) == 3
    assert recapture.cells != board.cells
    assert recapture.cells != prepared.cells


def test_problem_24_capturing_two_does_not_reduce_white_liberties():
    board = Board.from_ascii(PROBLEM_24)
    taken = board.play(2, 0, BLACK)
    assert taken is not None
    assert taken.get(3, 0) == 0
    assert taken.get(3, 1) == 0
    _, liberties = taken.group_and_liberties(1, 1)
    assert liberties == frozenset({(0, 1), (0, 2), (1, 0)})


def test_problem_26_simple_snapback_retakes_seven_white_stones():
    board = Board.from_ascii(PROBLEM_26)
    prepared = board.play(0, 1, BLACK)
    assert prepared is not None
    prepared = prepared.play(1, 0, WHITE)
    assert prepared is not None
    prepared = prepared.play(1, 4, BLACK)
    assert prepared is not None
    prepared = prepared.play(1, 3, WHITE)
    assert prepared is not None
    filled = prepared.play(0, 4, BLACK)
    assert filled is not None

    taken = filled.play(0, 2, WHITE)
    assert taken is not None
    assert taken.get(1, 2) == 0
    group, liberties = taken.group_and_liberties(0, 2)
    assert (1, 3) in group
    assert liberties == frozenset({(1, 2)})

    recapture = taken.play(1, 2, BLACK)
    assert recapture is not None
    assert _count(taken, WHITE) - _count(recapture, WHITE) == 7
    assert recapture.cells != filled.cells


def test_problem_36_snapback_kill_retakes_six_white_stones():
    board = Board.from_ascii(PROBLEM_36)
    after_b1 = board.play(2, 5, BLACK)
    assert after_b1 is not None
    taken_two = after_b1.play(0, 6, WHITE)
    assert taken_two is not None
    assert _count(after_b1, BLACK) - _count(taken_two, BLACK) == 2

    after_b3 = taken_two.play(1, 6, BLACK)
    assert after_b3 is not None
    taken_one = after_b3.play(1, 7, WHITE)
    assert taken_one is not None
    assert taken_one.get(1, 6) == 0
    group, liberties = taken_one.group_and_liberties(1, 7)
    assert len(group) == 6
    assert liberties == frozenset({(1, 6)})

    recapture = taken_one.play(1, 6, BLACK)
    assert recapture is not None
    assert _count(taken_one, WHITE) - _count(recapture, WHITE) == 6
    assert recapture.cells != board.cells


def test_double_snapback_each_marked_stone_retakes_eight():
    board = Board.from_ascii(DOUBLE_SNAPBACK)
    left_stone, left_libs = board.group_and_liberties(3, 5)
    right_stone, right_libs = board.group_and_liberties(4, 4)
    assert left_stone == frozenset({(3, 5)})
    assert left_libs == frozenset({(3, 6)})
    assert right_stone == frozenset({(4, 4)})
    assert right_libs == frozenset({(4, 3)})

    left_take = board.play(3, 6, WHITE)
    assert left_take is not None
    assert left_take.get(3, 5) == 0
    group, liberties = left_take.group_and_liberties(3, 6)
    assert len(group) == 8
    assert liberties == frozenset({(3, 5)})
    left_snap = left_take.play(3, 5, BLACK)
    assert left_snap is not None
    assert _count(left_take, WHITE) - _count(left_snap, WHITE) == 8
    assert left_snap.cells != board.cells

    right_take = board.play(4, 3, WHITE)
    assert right_take is not None
    assert right_take.get(4, 4) == 0
    group, liberties = right_take.group_and_liberties(4, 3)
    assert len(group) == 8
    assert liberties == frozenset({(4, 4)})
    right_snap = right_take.play(4, 4, BLACK)
    assert right_snap is not None
    assert _count(right_take, WHITE) - _count(right_snap, WHITE) == 8
    assert right_snap.cells != board.cells


def test_move_one_space_further_white_a_is_snapback_of_three():
    board = Board.from_ascii(MOVE_ONE_SPACE)
    prepared = board.play(5, 6, BLACK)
    assert prepared is not None
    group, liberties = prepared.group_and_liberties(5, 6)
    assert group == frozenset({(5, 6)})
    assert liberties == frozenset({(4, 6), (6, 6)})

    taken = prepared.play(4, 6, WHITE)
    assert taken is not None
    assert taken.get(4, 5) == 0
    group, liberties = taken.group_and_liberties(4, 6)
    assert group == frozenset({(3, 5), (3, 6), (4, 6)})
    assert liberties == frozenset({(4, 5)})

    recapture = taken.play(4, 5, BLACK)
    assert recapture is not None
    assert recapture.get(3, 5) == 0
    assert recapture.get(3, 6) == 0
    assert recapture.get(4, 6) == 0
    assert _count(taken, WHITE) - _count(recapture, WHITE) == 3
    assert recapture.cells != board.cells
