from exact_math.board import Board
from exact_math.seki import detect_seki


CLASSIC_SEKI = """
.XXXX.
XOOOOX
XO..OX
XOOOOX
.XXXX.
......
"""


def test_classic_two_liberty_seki_on_a_board():
    board = Board.from_ascii(CLASSIC_SEKI)
    report = detect_seki(board, max_depth=10)
    assert report.is_seki
    assert report.fixed_point
