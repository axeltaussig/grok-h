"""Scoring edge cases: empty boards, dame, prisoners, and theorem gaps.

Sensei's Library area scoring counts surrounded empty plus living stones.
Territory scoring counts surrounded empty plus prisoners. Dame never
score. The equivalence checker currently treats handicap, play after
pass, and seki eyes as the only broken hypotheses.
"""

from __future__ import annotations

import pytest

from exact_math.board import Board
from exact_math.scoring import (
    area_minus_territory_gap,
    count_stones,
    score_board,
    territory_regions,
)


LIVE_TWO_EYES = """
XXXXXXX
X.X.XXX
XXXXXXX
.......
OOOOOOO
O.O.OOO
OOOOOOO
"""

WHITE_LAST = """
XXXOO
X.X.O
XXXOO
XOO.O
XXOOO
"""

# Neutral points sit between the two colours. Neither ruleset awards them.
DAME_CORRIDOR = """
XXXXOOO
XXXXOOO
XXXXOOO
.......
XXXXOOO
XXXXOOO
XXXXOOO
"""


def test_unknown_ruleset_is_rejected():
    with pytest.raises(ValueError, match="unknown ruleset"):
        score_board(Board.empty(3), ruleset="chinese")  # type: ignore[arg-type]


def test_empty_board_is_all_dame_under_both_rulesets():
    board = Board.empty(3)
    assert count_stones(board) == (0, 0)
    assert territory_regions(board) == (0, 0, 0, 0, 9)
    area = score_board(board, ruleset="area")
    territory = score_board(board, ruleset="territory")
    assert area.dame == territory.dame == 9
    assert area.black == area.white == 0
    assert territory.black == territory.white == 0
    assert area.black_territory == territory.black_territory == 0


def test_default_ruleset_is_territory_and_stores_last_move():
    board = Board.from_ascii(WHITE_LAST)
    report = score_board(board, last_move="white")
    assert report.ruleset == "territory"
    assert report.last_move == "white"
    assert report.margin == report.black - report.white


def test_handicap_note_is_recorded_without_changing_the_count():
    board = Board.from_ascii(WHITE_LAST)
    plain = score_board(board, ruleset="territory")
    handicapped = score_board(board, ruleset="territory", handicap=2)
    assert handicapped.black == plain.black
    assert handicapped.white == plain.white
    assert any("handicap 2" in note for note in handicapped.notes)


def test_dame_corridor_scores_for_neither_side():
    board = Board.from_ascii(DAME_CORRIDOR)
    area = score_board(board, ruleset="area")
    territory = score_board(board, ruleset="territory")
    assert area.dame == 7
    assert territory.dame == 7
    assert area.black_territory == area.white_territory == 0
    assert territory.black == territory.white == 0
    assert area.black == area.black_stones
    assert area.white == area.white_stones


def test_area_scoring_ignores_prisoners_territory_adds_them():
    board = Board.from_ascii(LIVE_TWO_EYES)
    area = score_board(board, ruleset="area", black_prisoners=4, white_prisoners=2)
    territory = score_board(
        board, ruleset="territory", black_prisoners=4, white_prisoners=2
    )
    plain_area = score_board(board, ruleset="area")
    assert area.black == plain_area.black
    assert area.white == plain_area.white
    assert territory.black == 2 + 4
    assert territory.white == 2 + 2


def test_seki_eye_marker_on_a_dame_point_does_not_reclassify_live_eyes():
    board = Board.from_ascii(LIVE_TWO_EYES)
    report = score_board(board, ruleset="territory", seki_eyes=[(3, 0)])
    assert report.black_seki_eyes == 0
    assert report.white_seki_eyes == 0
    assert report.black_territory == 2
    assert report.white_territory == 2
    assert report.dame == 7


def test_komi_applies_to_white_under_default_territory_scoring():
    board = Board.from_ascii(LIVE_TWO_EYES)
    report = score_board(board, komi=0.5)
    assert report.white == 2 + 0.5
    assert report.black == 2
    assert report.komi == 0.5


def test_prisoners_can_break_the_numeric_gap_while_hypotheses_still_hold():
    """The checker does not treat prisoner counts as a theorem hypothesis.

    On this White-last board, area margin is 0. Adding unequal prisoners
    changes only the territory margin, so the predicted gap of 0 fails
    even though handicap / pass / seki-eye hypotheses still hold.
    """
    board = Board.from_ascii(LIVE_TWO_EYES)
    report = area_minus_territory_gap(
        board, last_move="white", black_prisoners=2, white_prisoners=1
    )
    assert report.hypotheses_hold is True
    assert report.predicted_gap == 0
    assert report.area_margin == 0
    assert report.territory_margin == 1
    assert report.matches_theorem is False
