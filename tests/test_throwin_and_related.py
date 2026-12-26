"""Sensei's Library throw-in, crane's nest, sending-two, and shortage diagrams.

These tests play dump SGF lines on Board.play. Immediate recapture is
legal on this board. The tests do not require a ko-recapture ban or a
superko rule.
"""

from exact_math.board import BLACK, WHITE, Board


# 2009 ThrowIn Example 1, 9×9 crop.
THROW_IN_EX1 = """
..O......
OOOOOX.X.
....XX...
.XXX..X..
.........
.........
.........
.........
.........
"""

# 2009 ThrowIn Example 2, 8×8 crop.
THROW_IN_EX2 = """
.XO.OX..
.XO.OX..
.X.OXX..
...O....
.X.OX...
..O.X...
..O.....
........
"""

# 2009 ThrowIn Example 3, 9×9 crop.
THROW_IN_EX3 = """
.....XX..
..XXXOXO.
.XOOOOXO.
.XX...OO.
....O....
..X......
.........
.........
.........
"""

# 2009 CranesNestTesuji start, 10×10 crop. Black 1 is already the intent;
# the test plays Black 1 at (4, 4) from this setup.
CRANE_NEST = """
..........
.O........
..OO......
.OX.....X.
.OX...X.X.
.OX.......
..OO......
.O........
..........
..........
"""

# 2009 ThrowInUnderThree Example 1, 8×8 crop.
UNDER_THREE_EX1 = """
........
........
........
..XXX.O.
.XOOX.O.
.XXOXXO.
.XOOOXO.
.X...O..
"""

# 2009 ThrowInUnderThree Example 2, 10×10 crop.
UNDER_THREE_EX2 = """
..........
..........
..........
..........
..........
.XX.....O.
XOOX......
.XOXXXXOO.
.XOXOOO...
..OO......
"""

# 2009 SendingTwoReturningOne seki, 6×6 crop.
SEND_TWO = """
.O.XO.
XOXXO.
.XXOO.
XXO...
OOO.O.
......
"""

# 2009 SendingThreeReturningOne start, 7×7 crop.
SEND_THREE = """
XX.XOX.
.OX.OX.
OOOOOX.
XXXXXX.
.......
.......
.......
"""

# 2009 CaptureThreeRecaptureOne start, 8×8 crop.
CAPTURE_THREE = """
........
..OOOX..
.OXXX.X.
..OOOX..
........
........
........
........
"""

# 2009 ShortageOfLibertiesExercise1 start, 8×8 crop.
SHORTAGE_EX1 = """
........
........
........
........
XXXXX...
OOOOOXX.
XO...OX.
.O..X...
"""

# 2009 ShortageOfLibertiesExercise2 start, 11×11 crop. Point a is (7, 9).
SHORTAGE_EX2 = """
...........
........O..
.......XO..
...........
......XXXO.
.......OXO.
.......XO..
.......XO..
........XO.
........XX.
...........
"""

# 2009 SecondLessonInThrowins start, 10×10 crop.
SECOND_LESSON = """
..........
..........
..........
..........
..........
.X.X.X.O..
........O.
..OOOXX.X.
.O.XXO.O..
.....O....
"""


def _count(board: Board, color: int) -> int:
    return sum(1 for point in board.points() if board.get(*point) == color)


def test_throw_in_example_1_false_eye_survives_white_capture():
    board = Board.from_ascii(THROW_IN_EX1)
    grabbed = board.play(0, 5, WHITE)
    assert grabbed is not None
    thrown = grabbed.play(0, 4, BLACK)
    assert thrown is not None
    group, liberties = thrown.group_and_liberties(0, 4)
    assert group == frozenset({(0, 4)})
    assert liberties == frozenset({(0, 3)})
    taken = thrown.play(0, 3, WHITE)
    assert taken is not None
    assert taken.get(0, 4) == 0
    assert taken.get(0, 3) == WHITE
    assert taken.get(0, 5) == WHITE


def test_throw_in_example_2_leaves_white_with_one_liberty():
    board = Board.from_ascii(THROW_IN_EX2)
    thrown = board.play(1, 3, BLACK)
    assert thrown is not None
    taken = thrown.play(0, 3, WHITE)
    assert taken is not None
    filled = taken.play(2, 2, BLACK)
    assert filled is not None
    group, liberties = filled.group_and_liberties(0, 2)
    assert liberties == frozenset({(1, 3)})
    assert (0, 3) in group
    assert (0, 4) in group


def test_throw_in_example_3_connect_and_die_captures_nine():
    board = Board.from_ascii(THROW_IN_EX3)
    after = board.play(0, 4, WHITE)
    assert after is not None
    after = after.play(0, 3, BLACK)
    assert after is not None
    after = after.play(0, 7, WHITE)
    assert after is not None
    after = after.play(0, 4, BLACK)
    assert after is not None
    connected = after.play(1, 1, WHITE)
    assert connected is not None
    group, liberties = connected.group_and_liberties(0, 3)
    assert liberties == frozenset({(0, 2)})
    captured = connected.play(0, 2, WHITE)
    assert captured is not None
    assert _count(connected, BLACK) - _count(captured, BLACK) == 9


def test_crane_nest_white_2_then_capture_takes_six_black_stones():
    board = Board.from_ascii(CRANE_NEST)
    after = board.play(4, 4, BLACK)
    assert after is not None
    after = after.play(4, 3, WHITE)
    assert after is not None
    after = after.play(5, 3, BLACK)
    assert after is not None
    after = after.play(5, 4, WHITE)
    assert after is not None
    after = after.play(3, 3, BLACK)
    assert after is not None
    after = after.play(3, 4, WHITE)
    assert after is not None
    after = after.play(4, 5, WHITE)
    assert after is not None
    group, liberties = after.group_and_liberties(4, 2)
    assert liberties == frozenset({(4, 3)})
    captured = after.play(4, 3, WHITE)
    assert captured is not None
    assert _count(after, BLACK) - _count(captured, BLACK) == 6


def test_throw_in_under_three_example_1_connect_leaves_one_liberty():
    board = Board.from_ascii(UNDER_THREE_EX1)
    thrown = board.play(7, 4, BLACK)
    assert thrown is not None
    connected = thrown.play(7, 2, WHITE)
    assert connected is not None
    group, liberties = connected.group_and_liberties(7, 2)
    assert liberties == frozenset({(7, 3)})
    assert (6, 2) in group


def test_throw_in_under_three_example_2_puts_white_in_atari_and_captures_six():
    board = Board.from_ascii(UNDER_THREE_EX2)
    thrown = board.play(9, 4, BLACK)
    assert thrown is not None
    group, liberties = thrown.group_and_liberties(9, 2)
    assert liberties == frozenset({(9, 1)})
    captured = thrown.play(9, 1, BLACK)
    assert captured is not None
    assert _count(thrown, WHITE) - _count(captured, WHITE) == 6


def test_sending_two_returning_one_restores_the_board():
    board = Board.from_ascii(SEND_TWO)
    sent = board.play(0, 0, BLACK)
    assert sent is not None
    group, liberties = sent.group_and_liberties(0, 0)
    assert group == frozenset({(0, 0), (1, 0)})
    assert liberties == frozenset({(2, 0)})
    taken = sent.play(2, 0, WHITE)
    assert taken is not None
    assert taken.get(0, 0) == 0
    assert taken.get(1, 0) == 0
    restored = taken.play(1, 0, BLACK)
    assert restored is not None
    assert restored.get(2, 0) == 0
    assert restored.cells == board.cells


def test_sending_three_returning_one_captures_three_then_one():
    board = Board.from_ascii(SEND_THREE)
    sent = board.play(1, 0, BLACK)
    assert sent is not None
    taken = sent.play(0, 2, WHITE)
    assert taken is not None
    assert _count(sent, BLACK) - _count(taken, BLACK) == 3
    returned = taken.play(0, 1, BLACK)
    assert returned is not None
    assert _count(taken, WHITE) - _count(returned, WHITE) == 1
    assert returned.cells != board.cells


def test_capture_three_recapture_one_is_legal_and_does_not_restore():
    board = Board.from_ascii(CAPTURE_THREE)
    group, liberties = board.group_and_liberties(2, 3)
    assert group == frozenset({(2, 2), (2, 3), (2, 4)})
    assert liberties == frozenset({(2, 5)})
    taken = board.play(2, 5, WHITE)
    assert taken is not None
    assert _count(board, BLACK) - _count(taken, BLACK) == 3
    recapture = taken.play(2, 4, BLACK)
    assert recapture is not None
    assert recapture.get(2, 5) == 0
    assert recapture.cells != board.cells
    assert recapture.get(2, 3) == 0


def test_shortage_exercise_1_black_captures_the_whole_white_group():
    board = Board.from_ascii(SHORTAGE_EX1)
    after = board.play(6, 3, BLACK)
    assert after is not None
    after = after.play(6, 4, WHITE)
    assert after is not None
    after = after.play(7, 5, BLACK)
    assert after is not None
    after = after.play(7, 3, WHITE)
    assert after is not None
    after = after.play(7, 2, BLACK)
    assert after is not None
    after = after.play(6, 2, WHITE)
    assert after is not None
    group, liberties = after.group_and_liberties(6, 2)
    assert liberties == frozenset({(7, 0)})
    captured = after.play(7, 0, BLACK)
    assert captured is not None
    assert _count(captured, WHITE) == 0
    assert _count(after, WHITE) == 10


def test_shortage_exercise_2_double_atari_at_a_captures_nothing():
    board = Board.from_ascii(SHORTAGE_EX2)
    atari = board.play(7, 9, BLACK)
    assert atari is not None
    assert _count(atari, WHITE) == _count(board, WHITE)
    left, left_libs = atari.group_and_liberties(6, 8)
    right, right_libs = atari.group_and_liberties(8, 9)
    assert left == frozenset({(6, 8), (7, 8)})
    assert left_libs == frozenset({(6, 9)})
    assert right == frozenset({(8, 9)})
    assert right_libs == frozenset({(8, 10)})


def test_shortage_exercise_2_solution_first_atari_and_point_six_shortage():
    board = Board.from_ascii(SHORTAGE_EX2)
    after = board.play(6, 9, BLACK)
    assert after is not None
    group, liberties = after.group_and_liberties(6, 8)
    assert liberties == frozenset({(7, 9)})
    after = after.play(7, 9, WHITE)
    assert after is not None
    after = after.play(6, 10, BLACK)
    assert after is not None
    connected = after.play(7, 10, WHITE)
    assert connected is not None
    group, liberties = connected.group_and_liberties(7, 10)
    assert liberties == frozenset({(8, 10)})


def test_second_lesson_throw_in_fails_and_peep_is_the_correct_line():
    board = Board.from_ascii(SECOND_LESSON)
    after = board.play(8, 6, BLACK)
    assert after is not None
    after = after.play(9, 6, WHITE)
    assert after is not None

    failed = after.play(9, 7, BLACK)
    assert failed is not None
    failed = failed.play(9, 8, WHITE)
    assert failed is not None
    failed = failed.play(9, 4, BLACK)
    assert failed is not None
    # Dump solution: White has a or b. Local a is (8, 2), b is (7, 7).
    assert failed.get(8, 2) == 0
    assert failed.get(7, 7) == 0
    assert failed.play(8, 2, WHITE) is not None
    assert failed.play(7, 7, WHITE) is not None

    peep = after.play(9, 8, BLACK)
    assert peep is not None
    peep = peep.play(8, 8, WHITE)
    assert peep is not None
    peep = peep.play(9, 4, BLACK)
    assert peep is not None
    peep = peep.play(9, 7, WHITE)
    assert peep is not None
    peep = peep.play(8, 9, BLACK)
    assert peep is not None
    assert peep.get(8, 9) == BLACK
