"""Sensei's Library Snapback and Capture two, recapture one.

Snapback: Black captures one White stone and is left with one liberty;
White immediately retakes three Black stones. Capture two, recapture one
is legal at once and is not a ko: the board does not restore.
"""

from exact_math.board import BLACK, WHITE, Board


# 2009 Snapback diagram, padded as a 7×7 crop.
SNAPBACK = """
.......
.XOOO..
.XOXXO.
..XO.O.
..XXOO.
..X.XX.
.......
"""

# 2009 Capture two, recapture one diagram, padded to 9×9.
CAPTURE_TWO = """
.........
.........
...XXO...
..XOO.O..
...XXO...
.........
.........
.........
.........
"""


def test_snapback_black_capture_leaves_one_liberty_and_white_retakes_three():
    board = Board.from_ascii(SNAPBACK)
    taken = board.play(3, 4, BLACK)
    assert taken is not None
    assert taken.get(3, 3) == 0
    group, liberties = taken.group_and_liberties(3, 4)
    assert group == frozenset({(2, 3), (2, 4), (3, 4)})
    assert liberties == frozenset({(3, 3)})
    recapture = taken.play(3, 3, WHITE)
    assert recapture is not None
    assert recapture.get(2, 3) == 0
    assert recapture.get(2, 4) == 0
    assert recapture.get(3, 4) == 0
    assert recapture.get(3, 3) == WHITE


def test_sl_capture_two_recapture_one_is_legal_and_does_not_restore():
    board = Board.from_ascii(CAPTURE_TWO)
    taken = board.play(3, 5, BLACK)
    assert taken is not None
    assert taken.get(3, 3) == 0
    assert taken.get(3, 4) == 0
    recapture = taken.play(3, 4, WHITE)
    assert recapture is not None
    assert recapture.get(3, 5) == 0
    assert recapture.cells != board.cells
    assert recapture.get(3, 3) == 0
