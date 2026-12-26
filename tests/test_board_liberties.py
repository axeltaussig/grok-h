"""Board-to-OL/EL/IL extractor, including corner eyespace corrections."""

from exact_math.board import BLACK, WHITE, Board
from exact_math.board_liberties import (
    centre_eye_liberties,
    extract_race_liberties,
    find_fighting_race,
    hunter_counts,
)
from exact_math.hunter_types import SideEyes, classify_hunter_type, evaluate_hunter_fight
from exact_math.libgame import Outcome


# Classic two-liberty seki: two shared liberties, no outside, no eye.
CLASSIC_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""

# Local centre squared four, disconnected from any rim.
CENTRE_SQUARE_FOUR = """
.........
.........
..XXXX...
..X..X...
..X..X...
..XXXX...
.........
...OOO...
.........
"""

# Squared four on the top edge. SL SquaredFour: anywhere except the
# corner, square four still has five liberties.
SIDE_SQUARE_FOUR = """
XX..XX...
XX..XX...
XXXXXX...
.........
.........
...OOO...
.........
.........
.........
"""

# Corner squared four: Black owns the 2x2 in the upper-left.
CORNER_SQUARE_FOUR = """
..XX.....
..X......
XXX......
.........
..OOO....
..O.O....
..OOO....
.........
.........
"""

# Corner squared four after Black plays the preventing stone at (0,0).
CORNER_SQUARE_FOUR_PREVENTED = """
X.XX.....
..X......
XXX......
.........
..OOO....
..O.O....
..OOO....
.........
.........
"""

# One-point eye for Black, White has none.
EYE_VS_NO_EYE = """
.........
..XXX....
..X.X....
..XXX....
.........
...OOO...
.........
.........
.........
"""

# Straight two-point eye for Black.
SMALL_TWO_POINT_EYE = """
.........
..XXXX...
..X..X...
..XXXX...
.........
...OOO...
.........
.........
.........
"""

# No-eye fight with shared liberties between two local groups.
NO_EYE_SHARED = """
.........
..XXX....
..XOX....
..X.X....
..XOX....
..XXX....
.........
.........
.........
"""

# Open liberties of a centre stone are outside liberties, not an eye.
OPEN_LIBERTIES = """
.........
.........
.........
....X....
.........
.........
....O....
.........
.........
"""


def test_centre_eye_liberty_table():
    assert [centre_eye_liberties(n) for n in range(1, 8)] == [1, 2, 3, 5, 8, 12, 17]


def test_classic_seki_shared_liberties_are_inside_not_outside():
    board = Board.from_ascii(CLASSIC_SEKI)
    race = extract_race_liberties(board, (0, 0), (1, 1))
    assert race.shared == 2
    assert race.shared_points == frozenset({(2, 2), (2, 3)})
    assert race.black.outside == 0
    assert race.white.outside == 0
    assert race.black.eye_liberties == 0
    assert race.white.eye_liberties == 0
    assert (3, 1) in race.white.group
    b, w, shared = hunter_counts(race)
    report = evaluate_hunter_fight(SideEyes(**b), SideEyes(**w), shared)
    assert report.outcome == Outcome.SEKI


def test_no_eye_race_shared_points_touch_both_colours():
    board = Board.from_ascii(NO_EYE_SHARED)
    race = extract_race_liberties(board, (1, 2), (2, 3))
    assert race.black.eye_size == 0
    assert race.white.eye_size == 0
    assert race.shared >= 1
    for r, c in race.shared_points:
        black_touch = white_touch = False
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < board.size and 0 <= nc < board.size:
                if board.get(nr, nc) == BLACK:
                    black_touch = True
                if board.get(nr, nc) == WHITE:
                    white_touch = True
        assert black_touch and white_touch
    assert race.black.outside_points.isdisjoint(race.shared_points)
    assert race.white.outside_points.isdisjoint(race.shared_points)
    assert race.black.outside == len(race.black.outside_points)
    assert race.white.outside == len(race.white.outside_points)


def test_open_liberties_are_outside_not_eyes():
    board = Board.from_ascii(OPEN_LIBERTIES)
    race = extract_race_liberties(board, (3, 4), (6, 4))
    assert race.black.eye_size == 0
    assert race.white.eye_size == 0
    assert race.black.outside == 4
    assert race.white.outside == 4
    assert race.shared == 0


def test_centre_squared_four_is_five_eye_liberties():
    board = Board.from_ascii(CENTRE_SQUARE_FOUR)
    race = extract_race_liberties(board, (2, 2), (7, 3))
    assert race.black.eye_size == 4
    assert race.black.eye_liberties == 5
    assert race.black.big_eye
    assert race.black.eyespaces[0].location == "center"
    assert race.black.eyespaces[0].shape == "square four"


def test_side_squared_four_stays_five_liberties():
    board = Board.from_ascii(SIDE_SQUARE_FOUR)
    race = extract_race_liberties(board, (0, 0), (5, 3))
    assert race.black.eye_size == 4
    assert race.black.eyespaces[0].location == "edge"
    assert race.black.eye_liberties == 5
    assert race.black.big_eye


def test_corner_squared_four_is_three_liberties_not_five():
    board = Board.from_ascii(CORNER_SQUARE_FOUR)
    race = extract_race_liberties(board, (0, 2), (4, 2))
    assert race.black.eye_size == 4
    assert race.black.eyespaces[0].location == "corner"
    assert set(race.black.eyespaces[0].empty) == {(0, 0), (0, 1), (1, 0), (1, 1)}
    assert race.black.eye_liberties == 3
    assert race.black.small_eye
    assert not race.black.big_eye


def test_corner_squared_four_after_preventing_inner_eye_is_two():
    board = Board.from_ascii(CORNER_SQUARE_FOUR_PREVENTED)
    race = extract_race_liberties(board, (0, 2), (4, 2))
    assert race.black.eye_liberties == 2


def test_one_point_eye_counts_as_one_eye_liberty():
    board = Board.from_ascii(EYE_VS_NO_EYE)
    race = extract_race_liberties(board, (1, 2), (5, 3))
    assert race.black.eye_size == 1
    assert race.black.eye_liberties == 1
    assert race.white.eye_size == 0
    b, w, shared = hunter_counts(race)
    kind = classify_hunter_type(SideEyes(**b), SideEyes(**w), shared)
    assert kind.value == 3  # one eye vs no eye


def test_two_point_eye_counts_as_two_eye_liberties():
    board = Board.from_ascii(SMALL_TWO_POINT_EYE)
    race = extract_race_liberties(board, (1, 2), (5, 3))
    assert race.black.eye_size == 2
    assert race.black.eye_liberties == 2
    assert race.black.small_eye


def test_extracted_counts_feed_hunter_types():
    board = Board.from_ascii(CORNER_SQUARE_FOUR)
    race = extract_race_liberties(board, (0, 2), (4, 2))
    b, w, shared = hunter_counts(race)
    black = SideEyes(**b)
    white = SideEyes(**w)
    assert black.eye_liberties == 3
    report = evaluate_hunter_fight(black, white, shared)
    assert report.black_count >= 0
    assert report.white_count >= 0


def test_find_fighting_race_on_classic_seki():
    board = Board.from_ascii(CLASSIC_SEKI)
    race = find_fighting_race(board)
    assert race is not None
    assert race.shared == 2
    assert race.black.outside == 0
    assert race.white.outside == 0


def test_physical_shared_points_are_not_counted_as_outside():
    board = Board.from_ascii(CLASSIC_SEKI)
    race = extract_race_liberties(board, (0, 0), (1, 1))
    assert race.black.outside_points.isdisjoint(race.shared_points)
    assert race.white.outside_points.isdisjoint(race.shared_points)
    assert race.black.physical_liberties == race.shared
    assert race.white.physical_liberties == race.shared


def test_exclusive_is_outside_plus_eye_liberties():
    board = Board.from_ascii(CENTRE_SQUARE_FOUR)
    race = extract_race_liberties(board, (2, 2), (7, 3))
    assert race.black.exclusive == race.black.outside + race.black.eye_liberties
    assert race.white.exclusive == race.white.outside + race.white.eye_liberties


def test_centre_and_corner_squared_four_differ_by_two_liberties():
    centre = extract_race_liberties(
        Board.from_ascii(CENTRE_SQUARE_FOUR), (2, 2), (7, 3)
    )
    corner = extract_race_liberties(
        Board.from_ascii(CORNER_SQUARE_FOUR), (0, 2), (4, 2)
    )
    assert centre.black.eye_size == corner.black.eye_size == 4
    assert centre.black.eye_liberties == 5
    assert corner.black.eye_liberties == 3


def test_centre_bulky_five_is_eight_eye_liberties():
    diagram = """
.........
..XXXX...
..X..X...
..X..X...
..XX.X...
..XXX....
.........
...OOO...
.........
"""
    board = Board.from_ascii(diagram)
    race = extract_race_liberties(board, (1, 2), (7, 3))
    assert race.black.eye_size == 5
    assert race.black.eye_liberties == 8
    assert race.black.big_eye
    assert race.black.eyespaces[0].shape == "bulky five"


def test_nakade_stone_subtracts_from_big_eye_liberties():
    # Centre square four with one White stone inside: 5 - 1 = 4.
    diagram = """
.........
.........
..XXXX...
..X.OX...
..X..X...
..XXXX...
.........
...OOO...
.........
"""
    board = Board.from_ascii(diagram)
    race = extract_race_liberties(board, (2, 2), (7, 3))
    assert race.black.eye_size == 4
    assert race.black.eyespaces[0].stones_inside == frozenset({(3, 4)})
    assert race.black.eye_liberties == 4


def test_outside_liberties_exclude_eye_points():
    board = Board.from_ascii(CENTRE_SQUARE_FOUR)
    race = extract_race_liberties(board, (2, 2), (7, 3))
    assert race.black.eye_points.isdisjoint(race.black.outside_points)
    assert race.black.eye_points.isdisjoint(race.shared_points)
