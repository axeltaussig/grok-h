from exact_math.board import BLACK, WHITE, Board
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

# Independently alive groups, two eyes each. Those eyes are territory
# under both rulesets.
LIVE_TWO_EYES = """
XXXXXXX
X.X.XXX
XXXXXXX
.......
OOOOOOO
O.O.OOO
OOOOOOO
"""

# Two-liberty seki, no eyes. Shared liberties are dame.
NO_EYE_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""

# Real seki with eyes (Sensei's Library: both groups have one eye and
# share a liberty). Filling the shared liberty lets the opponent fill
# the mover's eye and capture, so neither side plays.
# Black eye (1,1), White eye (3,3), shared liberty (5,4).
SEKI_WITH_EYES = """
XXXXXXX
X.XXXXX
XXOOOOX
XXO.OOX
XXOOOXX
XXXX.XX
XXXXXXX
"""
SEKI_EYE_POINTS = ((1, 1), (3, 3))


def _stones(board: Board, color: int) -> int:
    return sum(1 for p in board.points() if board.get(*p) == color)


def test_seki_with_eyes_is_mutual_capture_if_either_fills():
    """Scoring fixture check: the shared liberty is unplayable."""
    board = Board.from_ascii(SEKI_WITH_EYES)
    black_fill = board.play(5, 4, BLACK)
    white_fill = board.play(5, 4, WHITE)
    assert black_fill is not None and white_fill is not None
    white_takes_black = black_fill.play(1, 1, WHITE)
    black_takes_white = white_fill.play(3, 3, BLACK)
    assert white_takes_black is not None
    assert black_takes_white is not None
    assert _stones(white_takes_black, BLACK) == 0
    assert _stones(black_takes_white, WHITE) == 0


def test_territory_drops_seki_eyes_area_keeps_them():
    board = Board.from_ascii(SEKI_WITH_EYES)
    area = score_board(board, ruleset="area", seki_eyes=SEKI_EYE_POINTS)
    territory = score_board(board, ruleset="territory", seki_eyes=SEKI_EYE_POINTS)
    assert area.black_seki_eyes == 1
    assert area.white_seki_eyes == 1
    assert area.dame == 1
    assert territory.dame == 1
    assert area.black == area.black_stones + area.black_seki_eyes
    assert area.white == area.white_stones + area.white_seki_eyes
    assert territory.black == 0
    assert territory.white == 0
    assert area.black == territory.black + area.black_stones + area.black_seki_eyes
    assert area.white == territory.white + area.white_stones + area.white_seki_eyes
    assert "does not count seki eye points" in territory.notes[0]
    assert "counts seki eye points" in area.notes[0]


def test_live_two_eyes_count_under_both_rulesets():
    board = Board.from_ascii(LIVE_TWO_EYES)
    area = score_board(board, ruleset="area")
    territory = score_board(board, ruleset="territory")
    assert area.black_territory == 2
    assert area.white_territory == 2
    assert area.black_seki_eyes == 0
    assert territory.black == 2
    assert territory.white == 2
    assert area.black == area.black_stones + 2
    assert area.white == area.white_stones + 2


def test_no_eye_seki_shared_liberties_are_dame():
    board = Board.from_ascii(NO_EYE_SEKI)
    area = score_board(board, ruleset="area")
    territory = score_board(board, ruleset="territory")
    assert area.dame == 2
    assert territory.dame == 2
    assert area.black_territory == area.white_territory == 0
    assert territory.black == territory.white == 0
    assert area.black == area.black_stones
    assert area.white == area.white_stones


def test_prisoners_count_in_territory_not_area():
    board = Board.from_ascii(LIVE_TWO_EYES)
    area = score_board(board, ruleset="area", black_prisoners=3, white_prisoners=1)
    territory = score_board(
        board, ruleset="territory", black_prisoners=3, white_prisoners=1
    )
    assert territory.black == 2 + 3
    assert territory.white == 2 + 1
    assert area.black == area.black_stones + 2
    assert area.white == area.white_stones + 2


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
    report = area_minus_territory_gap(
        board, seki_eyes=SEKI_EYE_POINTS, last_move="white"
    )
    assert not report.hypotheses_hold
    assert not report.matches_theorem
    assert "seki with eyes" in report.reason
    area = score_board(board, ruleset="area", seki_eyes=SEKI_EYE_POINTS)
    territory = score_board(board, ruleset="territory", seki_eyes=SEKI_EYE_POINTS)
    # Each side keeps one seki eye under area and loses it under territory.
    assert area.black - territory.black == area.black_stones + 1
    assert area.white - territory.white == area.white_stones + 1
