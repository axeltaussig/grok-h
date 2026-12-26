from exact_math.board import Board
from exact_math.seki import detect_seki


# Two shared liberties at the centre. Filling either one lets the
# opponent fill the other and capture, so neither side plays: seki.
CLASSIC_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""


def test_classic_two_liberty_seki_on_a_board():
    board = Board.from_ascii(CLASSIC_SEKI)
    report = detect_seki(board, max_depth=10)
    assert report.is_seki
    assert report.fixed_point
