from exact_math.board import Board
from exact_math.scoring import area_minus_territory_gap, score_board


# Equal stones, one point of territory each, no seki eyes.
WHITE_LAST = """
XXXOO
X.X.O
XXXOO
XOO.O
XXOOO
"""

# Black has one extra stone on the board and prisoners are zero, matching
# Black's last move with equal captures. Territory margin is area − 1.
BLACK_LAST = """
XXX.O
X.X.O
XXXOO
X.OOO
XXOOO
"""

SEKI_WITH_EYES = """
XXXXX
X.X.X
XXXXX
OOOOO
O.O.O
"""


def test_territory_drops_seki_eyes_area_keeps_them():
    board = Board.from_ascii(SEKI_WITH_EYES)
    seki_eyes = ((1, 1), (1, 3), (4, 1), (4, 3))
    area = score_board(board, ruleset="area", seki_eyes=seki_eyes)
    territory = score_board(board, ruleset="territory", seki_eyes=seki_eyes)
    assert area.black_seki_eyes == 2
    assert area.white_seki_eyes == 2
    assert area.black == area.black_stones + area.black_territory + area.black_seki_eyes
    assert territory.black == territory.black_territory
    assert territory.white == territory.white_territory
    assert "does not count seki eye points" in territory.notes[0]
    assert area.margin != territory.margin


def test_equivalence_white_last_no_seki_eyes():
    board = Board.from_ascii(WHITE_LAST)
    report = area_minus_territory_gap(board, last_move="white")
    assert report.hypotheses_hold
    assert report.matches_theorem
    assert report.predicted_gap == 0
    assert report.area_margin == report.territory_margin


def test_equivalence_black_last_area_is_one_better():
    board = Board.from_ascii(BLACK_LAST)
    report = area_minus_territory_gap(board, last_move="black")
    assert report.hypotheses_hold
    assert report.matches_theorem
    assert report.predicted_gap == 1
    assert report.area_margin - report.territory_margin == 1


def test_seki_with_eyes_breaks_the_equivalence_theorem():
    board = Board.from_ascii(SEKI_WITH_EYES)
    seki_eyes = ((1, 1), (1, 3), (4, 1), (4, 3))
    report = area_minus_territory_gap(
        board, seki_eyes=seki_eyes, last_move="white"
    )
    assert not report.hypotheses_hold
    assert not report.matches_theorem
    assert "seki with eyes" in report.reason
