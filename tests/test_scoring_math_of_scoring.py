"""Scoring checks drawn from Sensei's Library Mathematics of Scoring.

The page defines `Sc - Sj = P + H + (Wz - Bz)`. This module records
`last_move` and `handicap` but does not take pass counts. Komi is added
to White under both rulesets, so it cancels in the gap. Handicap is a
note on `score_board` and a broken hypothesis on the equivalence checker;
it is not applied as a numeric `H` term.
"""

from __future__ import annotations

import inspect

from exact_math.board import Board
from exact_math.scoring import area_minus_territory_gap, score_board, territory_regions


WHITE_LAST = """
XXXOO
X.X.O
XXXOO
XOO.O
XXOOO
"""

BLACK_LAST = """
XXX.O
X.X.O
XXXOO
X.OOO
XXOOO
"""

LIVE_TWO_EYES = """
XXXXXXX
X.X.XXX
XXXXXXX
.......
OOOOOOO
O.O.OOO
OOOOOOO
"""

TWO_POINT_EYE = """
XXXXXXX
X..XXXX
XXXXXXX
.......
OOOOOOO
O.OOOOO
OOOOOOO
"""


def test_komi_cancels_in_the_area_minus_territory_gap():
    board = Board.from_ascii(WHITE_LAST)
    plain = area_minus_territory_gap(board, last_move="white", komi=0.0)
    komi = area_minus_territory_gap(board, last_move="white", komi=6.5)
    assert plain.hypotheses_hold and komi.hypotheses_hold
    assert plain.area_margin - plain.territory_margin == 0
    assert komi.area_margin - komi.territory_margin == 0
    assert komi.matches_theorem
    area = score_board(board, ruleset="area", komi=6.5)
    territory = score_board(board, ruleset="territory", komi=6.5)
    assert area.white == score_board(board, ruleset="area").white + 6.5
    assert territory.white == score_board(board, ruleset="territory").white + 6.5


def test_last_move_is_stored_without_changing_the_numeric_score():
    board = Board.from_ascii(BLACK_LAST)
    unset = score_board(board, ruleset="area")
    black_last = score_board(board, ruleset="area", last_move="black")
    white_last = score_board(board, ruleset="area", last_move="white")
    assert unset.last_move is None
    assert black_last.last_move == "black"
    assert white_last.last_move == "white"
    assert unset.black == black_last.black == white_last.black
    assert unset.white == black_last.white == white_last.white
    assert unset.margin == black_last.margin == white_last.margin


def test_equal_prisoners_keep_the_white_last_theorem():
    board = Board.from_ascii(LIVE_TWO_EYES)
    report = area_minus_territory_gap(
        board, last_move="white", black_prisoners=3, white_prisoners=3
    )
    assert report.hypotheses_hold is True
    assert report.predicted_gap == 0
    assert report.area_margin == report.territory_margin
    assert report.matches_theorem is True


def test_handicap_is_a_note_and_a_broken_hypothesis_not_a_numeric_h_term():
    """SL: n+1 handicap with White last gives Sc = Sj + n.

    This scorer never adds H to the numeric scores. Handicap 2 therefore
    leaves the same margins as handicap 0, while the checker refuses the
    three-hypothesis theorem.
    """
    board = Board.from_ascii(WHITE_LAST)
    plain_area = score_board(board, ruleset="area")
    handicapped_area = score_board(board, ruleset="area", handicap=2)
    plain_territory = score_board(board, ruleset="territory")
    handicapped_territory = score_board(board, ruleset="territory", handicap=2)
    assert handicapped_area.black == plain_area.black
    assert handicapped_area.white == plain_area.white
    assert handicapped_territory.black == plain_territory.black
    assert handicapped_territory.white == plain_territory.white
    assert any("handicap 2" in note for note in handicapped_area.notes)
    report = area_minus_territory_gap(board, last_move="white", handicap=2)
    assert report.hypotheses_hold is False
    assert report.matches_theorem is False
    assert "handicap" in report.reason
    assert report.area_margin - report.territory_margin == 0


def test_one_marked_seki_eye_point_reclassifies_the_whole_empty_region():
    board = Board.from_ascii(TWO_POINT_EYE)
    unmarked = territory_regions(board)
    marked = territory_regions(board, seki_eyes=[(1, 1)])
    assert unmarked[0] == 2
    assert unmarked[2] == 0
    assert marked[0] == 0
    assert marked[2] == 2
    area = score_board(board, ruleset="area", seki_eyes=[(1, 1)])
    territory = score_board(board, ruleset="territory", seki_eyes=[(1, 1)])
    assert area.black_seki_eyes == 2
    assert territory.black_seki_eyes == 2
    assert area.black == area.black_stones + 2
    assert territory.black == 0
    assert "dropped seki eyes: black 2, white 0" in territory.notes


def test_equivalence_checker_has_no_pass_count_parameters():
    params = inspect.signature(area_minus_territory_gap).parameters
    assert "last_move" in params
    assert "handicap" in params
    assert "play_after_pass" in params
    assert "white_passes" not in params
    assert "black_passes" not in params
    assert "Wz" not in params
    assert "Bz" not in params
