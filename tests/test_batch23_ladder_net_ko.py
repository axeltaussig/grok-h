"""Sensei's Library capture-three, triple ko, eternal life, ladder, net, squeeze.

These tests play dump SGF lines on Board.play. Immediate recapture is
legal on this board. The tests do not require a ko-recapture ban or a
superko rule.
"""

from exact_math.board import BLACK, WHITE, Board


# 2009 CaptureThreeToMakeAnEye edge start, 7×7 crop. White captures at (6, 5).
CAP3_EDGE = """
.......
.XXX...
XOO.X..
XO.OX..
XO.OX..
XOOOOXX
.OXXX..
"""

# Same edge shape after White has captured the three Black stones.
CAP3_EDGE_AFTER = """
.......
.XXX...
XOO.X..
XO.OX..
XO.OX..
XOOOOXX
.O...O.
"""

# 2009 CaptureThreeToMakeAnEye centre start, 8×8 crop. Black captures at (2, 5).
CAP3_CENTRE = """
.X.OO...
XXXXXO..
OXOOO.O.
.OXXXO..
.OO..O..
....O...
........
........
"""

# 2009 TripleKo start, 8×8 crop. Points a, b, c are (0, 3), (4, 4), (2, 3).
TRIPLE_KO = """
.XO.OXO.
.XOOXXO.
.XO.OXO.
.XOOXXO.
.XOX.XO.
.XOOXXO.
.XXXOOO.
........
"""

# 2009 EternalLife start, first line on the last row. Point a is (7, 2).
ETERNAL_LIFE = """
........
........
........
........
OOOOOO..
XXXXXO..
XOOOXXOO
.O.X.OX.
"""

# 2009 Ladder start, 8×8 crop. Black starts the ladder at (2, 3).
LADDER = """
........
........
........
...OX...
..XXOOO.
...O....
...O.O..
........
"""

# 2009 Net start, 8×8 crop. White nets at (5, 5). Marked Black stone is (4, 4).
NET = """
........
..X.X...
....XO..
.XXXOO..
...OX...
...O....
...O....
........
"""

# 2009 SqueezeTesuji lethal squeeze start, 8×8 crop.
SQUEEZE = """
........
.XOOX...
.OXOXO..
...XOO..
..XX....
...X....
........
........
"""

# 2009 NakadeExample3 start, 10×10 crop of the corner. Black's mistaken
# capture is at (0, 2).
NAKADE3 = """
.O.OOX.O..
XXOXXXXOX.
.XOOX.O.OO
OOOOX.O.XO
OXXOXOX.XO
X.XXXO....
.XOXXO....
.OOOXO....
....OO....
..........
"""


def _count(board: Board, color: int) -> int:
    return sum(1 for point in board.points() if board.get(*point) == color)


def test_capture_three_edge_takes_three_black_stones():
    board = Board.from_ascii(CAP3_EDGE)
    taken = board.play(6, 5, WHITE)
    assert taken is not None
    assert _count(board, BLACK) - _count(taken, BLACK) == 3
    assert taken.get(6, 2) == 0
    assert taken.get(6, 3) == 0
    assert taken.get(6, 4) == 0


def test_capture_three_edge_throw_in_still_lets_white_make_the_eye():
    board = Board.from_ascii(CAP3_EDGE_AFTER)
    thrown = board.play(6, 4, BLACK)
    assert thrown is not None
    eye = thrown.play(6, 3, WHITE)
    assert eye is not None
    assert eye.get(6, 3) == WHITE
    assert eye.get(6, 4) == 0
    group, liberties = eye.group_and_liberties(5, 1)
    assert (6, 1) in group
    assert (6, 3) in group
    assert (6, 4) in liberties


def test_capture_three_centre_takes_three_white_stones():
    board = Board.from_ascii(CAP3_CENTRE)
    taken = board.play(2, 5, BLACK)
    assert taken is not None
    assert _count(board, WHITE) - _count(taken, WHITE) == 3
    assert taken.get(2, 2) == 0
    assert taken.get(2, 3) == 0
    assert taken.get(2, 4) == 0
    group, liberties = taken.group_and_liberties(1, 1)
    assert (2, 2) in liberties
    assert (2, 3) in liberties
    assert (2, 4) in liberties


def test_triple_ko_six_move_cycle_restores_the_board():
    board = Board.from_ascii(TRIPLE_KO)
    after = board.play(0, 3, BLACK)
    assert after is not None
    assert after.get(0, 4) == 0
    after = after.play(4, 4, WHITE)
    assert after is not None
    assert after.get(4, 3) == 0
    after = after.play(2, 3, BLACK)
    assert after is not None
    assert after.get(2, 4) == 0
    after = after.play(0, 4, WHITE)
    assert after is not None
    assert after.get(0, 3) == 0
    after = after.play(4, 3, BLACK)
    assert after is not None
    assert after.get(4, 4) == 0
    after = after.play(2, 4, WHITE)
    assert after is not None
    assert after.get(2, 3) == 0
    assert after.cells == board.cells


def test_eternal_life_cycle_restores_the_board():
    board = Board.from_ascii(ETERNAL_LIFE)
    sacrificed = board.play(7, 2, BLACK)
    assert sacrificed is not None
    group, liberties = sacrificed.group_and_liberties(7, 2)
    assert group == frozenset({(7, 2), (7, 3)})
    assert liberties == frozenset({(7, 4)})
    taken = sacrificed.play(7, 4, WHITE)
    assert taken is not None
    assert taken.get(7, 2) == 0
    assert taken.get(7, 3) == 0
    recapture = taken.play(7, 3, BLACK)
    assert recapture is not None
    assert recapture.get(7, 4) == 0
    assert recapture.get(7, 5) == 0
    restored = recapture.play(7, 5, WHITE)
    assert restored is not None
    assert restored.get(7, 5) == WHITE
    assert restored.cells == board.cells


def test_ladder_playout_leaves_white_in_atari_then_captures():
    board = Board.from_ascii(LADDER)
    after = board
    for row, col, color in (
        (2, 3, BLACK),
        (3, 2, WHITE),
        (3, 1, BLACK),
        (2, 2, WHITE),
        (1, 2, BLACK),
        (2, 1, WHITE),
        (2, 0, BLACK),
        (1, 1, WHITE),
        (0, 1, BLACK),
    ):
        nxt = after.play(row, col, color)
        assert nxt is not None
        after = nxt
    group, liberties = after.group_and_liberties(3, 3)
    assert liberties == frozenset({(1, 0)})
    captured = after.play(1, 0, BLACK)
    assert captured is not None
    assert captured.get(3, 3) == 0
    assert _count(after, WHITE) - _count(captured, WHITE) == 5


def test_net_answers_black_escape_attempts():
    board = Board.from_ascii(NET)
    netted = board.play(5, 5, WHITE)
    assert netted is not None
    escaped_a = netted.play(5, 4, BLACK)
    assert escaped_a is not None
    blocked_b = escaped_a.play(6, 4, WHITE)
    assert blocked_b is not None
    group, liberties = blocked_b.group_and_liberties(4, 4)
    assert (5, 4) in group
    escaped_c = netted.play(4, 5, BLACK)
    assert escaped_c is not None
    blocked_d = escaped_c.play(4, 6, WHITE)
    assert blocked_d is not None
    group, liberties = blocked_d.group_and_liberties(4, 4)
    assert (4, 5) in group


def test_lethal_squeeze_leaves_white_with_one_liberty():
    board = Board.from_ascii(SQUEEZE)
    after = board.play(0, 3, BLACK)
    assert after is not None
    after = after.play(3, 2, WHITE)
    assert after is not None
    assert after.get(2, 2) == 0
    after = after.play(0, 2, BLACK)
    assert after is not None
    after = after.play(2, 2, WHITE)
    assert after is not None
    after = after.play(3, 1, BLACK)
    assert after is not None
    group, liberties = after.group_and_liberties(1, 2)
    assert liberties == frozenset({(2, 0)})
    assert len(group) == 6


def test_nakade_example_3_mistaken_capture_takes_two_white_stones():
    board = Board.from_ascii(NAKADE3)
    taken = board.play(0, 2, BLACK)
    assert taken is not None
    assert _count(board, WHITE) - _count(taken, WHITE) == 2
    assert taken.get(0, 3) == 0
    assert taken.get(0, 4) == 0
