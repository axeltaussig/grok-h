"""Extra seki-eye scoring cases from Sensei's Library.

Counting Points in Seki, Seki with Eyes Question 3, and the area/territory
equivalence theorem. Caller-supplied `seki_eyes` stay load-bearing: the
scorer does not invent seki status.
"""

from exact_math.board import BLACK, WHITE, Board, empty_region, surrounding_colors
from exact_math.scoring import area_minus_territory_gap, score_board
from exact_math.topology import one_point_eyes


# CountingPointsInSeki, 2009 SGF. Circles mark Black's two seki eyes;
# the square marks White's seki eye. Other enclosed empties are ordinary
# territory of independently alive groups.
COUNTING_POINTS_IN_SEKI = """
XXXX.OOO.
OX.XXXXXO
OOXXXOXXO
O.OOXOOXO
.OOXOOOOO
.OXXXO.XX
OOXXOOXXX
XXX.XOXXX
..XXXOXX.
"""
COUNTING_BLACK_SEKI_EYES = ((1, 2), (8, 8))
COUNTING_WHITE_SEKI_EYES = ((0, 8),)
COUNTING_SEKI_EYES = COUNTING_BLACK_SEKI_EYES + COUNTING_WHITE_SEKI_EYES

# Seki with Eyes Question 3, "one eye-no eye-one eye". White's eyes at
# a=(0,0) and b=(0,6). Japanese territory scores the seki 0-0; area
# counts the two White eye points.
Q3_ONE_EYE_NO_EYE_ONE_EYE = """
.O.X.O.OX..........
OOOXOOOOX..........
XXXOXXXXX..........
..XOOOOO...........
..X................
...X..OO...........
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
"""
Q3_WHITE_SEKI_EYES = ((0, 0), (0, 6))

# Two-point seki eye: Black's eyespace is a connected pair, White keeps
# a one-point eye, shared liberty at (5, 4).
TWO_POINT_SEKI_EYE = """
XXXXXXX
X..XXXX
XXXOOOX
XXO.OOX
XXOOOXX
XXXX.XX
XXXXXXX
"""
TWO_POINT_SEKI_EYES = ((1, 1), (1, 2), (3, 3))

# Independently alive two-eye groups. Those eyes stay territory under
# both rulesets even when a seki-eye list is empty.
LIVE_TWO_EYES = """
XXXXXXX
X.X.XXX
XXXXXXX
.......
OOOOOOO
O.O.OOO
OOOOOOO
"""

NO_EYE_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""

WHITE_LAST = """
XXXOO
X.X.O
XXXOO
XOO.O
XXOOO
"""


def test_counting_points_in_seki_marked_eyes_are_one_colour_regions():
    board = Board.from_ascii(COUNTING_POINTS_IN_SEKI)
    for point in COUNTING_BLACK_SEKI_EYES:
        region = empty_region(board, point)
        assert surrounding_colors(board, region) == {BLACK}
        assert point in one_point_eyes(board, BLACK)
    for point in COUNTING_WHITE_SEKI_EYES:
        region = empty_region(board, point)
        assert surrounding_colors(board, region) == {WHITE}
        assert point in one_point_eyes(board, WHITE)


def test_counting_points_in_seki_area_keeps_eyes_territory_drops_them():
    board = Board.from_ascii(COUNTING_POINTS_IN_SEKI)
    area = score_board(board, ruleset="area", seki_eyes=COUNTING_SEKI_EYES)
    territory = score_board(board, ruleset="territory", seki_eyes=COUNTING_SEKI_EYES)
    assert area.black_seki_eyes == 2
    assert area.white_seki_eyes == 1
    # Independent eyes of live groups still count as territory.
    assert area.black_territory == 3
    assert area.white_territory == 3
    assert territory.black == 3
    assert territory.white == 3
    assert area.black == area.black_stones + 3 + 2
    assert area.white == area.white_stones + 3 + 1
    unmarked = score_board(board, ruleset="territory")
    assert unmarked.black == 5
    assert unmarked.white == 4


def test_q3_one_eye_no_eye_one_eye_japanese_seki_is_zero_area_counts_white_eyes():
    board = Board.from_ascii(Q3_ONE_EYE_NO_EYE_ONE_EYE)
    assert set(one_point_eyes(board, WHITE)) == set(Q3_WHITE_SEKI_EYES)
    assert one_point_eyes(board, BLACK) == ()
    area = score_board(board, ruleset="area", seki_eyes=Q3_WHITE_SEKI_EYES)
    territory = score_board(board, ruleset="territory", seki_eyes=Q3_WHITE_SEKI_EYES)
    assert area.white_seki_eyes == 2
    assert area.black_seki_eyes == 0
    assert territory.black == 0
    assert territory.white == 0
    assert area.white == area.white_stones + 2
    assert area.black == area.black_stones


def test_two_point_seki_eye_counts_both_points_under_area_only():
    board = Board.from_ascii(TWO_POINT_SEKI_EYE)
    region = empty_region(board, (1, 1))
    assert region == frozenset({(1, 1), (1, 2)})
    assert surrounding_colors(board, region) == {BLACK}
    area = score_board(board, ruleset="area", seki_eyes=TWO_POINT_SEKI_EYES)
    territory = score_board(board, ruleset="territory", seki_eyes=TWO_POINT_SEKI_EYES)
    assert area.black_seki_eyes == 2
    assert area.white_seki_eyes == 1
    assert territory.black == territory.white == 0
    report = area_minus_territory_gap(
        board, seki_eyes=TWO_POINT_SEKI_EYES, last_move="white"
    )
    assert not report.hypotheses_hold
    assert "seki with eyes" in report.reason


def test_live_two_eyes_are_not_dropped_when_seki_list_is_empty():
    board = Board.from_ascii(LIVE_TWO_EYES)
    territory = score_board(board, ruleset="territory", seki_eyes=())
    assert territory.black == 2
    assert territory.white == 2
    assert territory.black_seki_eyes == 0


def test_komi_shifts_white_under_both_rulesets_without_changing_seki_split():
    board = Board.from_ascii(COUNTING_POINTS_IN_SEKI)
    area = score_board(
        board, ruleset="area", seki_eyes=COUNTING_SEKI_EYES, komi=6.5
    )
    territory = score_board(
        board, ruleset="territory", seki_eyes=COUNTING_SEKI_EYES, komi=6.5
    )
    assert area.white == area.white_stones + 3 + 1 + 6.5
    assert territory.white == 3 + 6.5
    assert area.black_seki_eyes == 2
    assert territory.black_seki_eyes == 2


def test_no_eye_seki_does_not_trip_the_seki_with_eyes_hypothesis():
    board = Board.from_ascii(NO_EYE_SEKI)
    area = score_board(board, ruleset="area")
    report = area_minus_territory_gap(board, last_move="white")
    assert area.black_seki_eyes == 0
    assert area.white_seki_eyes == 0
    assert report.hypotheses_hold
    assert "seki with eyes" not in report.reason


def test_handicap_play_after_pass_and_unknown_last_move_break_the_theorem():
    board = Board.from_ascii(WHITE_LAST)
    handicap = area_minus_territory_gap(board, last_move="white", handicap=2)
    after_pass = area_minus_territory_gap(
        board, last_move="white", play_after_pass=True
    )
    unknown = area_minus_territory_gap(board, last_move=None)
    assert not handicap.hypotheses_hold and "handicap" in handicap.reason
    assert not after_pass.hypotheses_hold and "play after" in after_pass.reason
    assert not unknown.hypotheses_hold and "last move unknown" in unknown.reason
    for report in (handicap, after_pass, unknown):
        assert not report.matches_theorem
