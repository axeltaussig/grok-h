"""L&D extractor: enclosed eyespace and outside liberties for eye-shape killing.

Round 4 added this path because capturing-race exclusive OL is a different
quantity. These cases lock the L&D counts on the SL rectangular-six 1-OL
board and on a corner square four whose 1-1 point is a sealed hole.
`extract_race_liberties` is left unchanged.
"""

from exact_math.board import Board
from exact_math.board_liberties import extract_race_liberties
from exact_math.eyes import classify_points
from exact_math.eyeshape_liberties import extract_eyeshape_liberties


RECT6_1_OL = """
..X...
..XO.O
..XO..
XXXO..
OOOO..
......
"""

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

# Seki with Eyes Question 1. A one-colour wall leaves 48- and 49-point
# empty regions that touch only Black or only White; those are open board.
Q1_SEKI_WITH_EYES = """
.............
.............
OO......O.OOO
XOO......OXXX
XO....OOOOX.X
XO....OXXX.XO
XXOO..OX.XXOO
.XXXOOXOOOOO.
...XOOXXXXXOO
...XXOX...XXX
.....X.......
.............
.............
"""

ONE_BLACK_STONE_OPEN_BOARD = """
X........
.........
.........
.........
.........
.........
.........
.........
.........
"""

ENCLOSED_FOUR_BY_FOUR = """
XXXXXX.
X....X.
X....X.
X....X.
X....X.
XXXXXX.
OOOOOO.
"""


def test_ld_extractor_finds_rectangular_six_and_one_outside_liberty():
    board = Board.from_ascii(RECT6_1_OL)
    extracted = extract_eyeshape_liberties(board, (0, 2))
    assert extracted.eyespaces
    space = extracted.eyespaces[0]
    assert space.shape == "rectangular six"
    assert space.location == "corner"
    assert space.empty == frozenset(
        {(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)}
    )
    assert extracted.outside == 1
    assert extracted.outside_points == frozenset({(0, 3)})
    classified = classify_points(
        space.empty, location=space.location, outside_liberties=extracted.outside
    )
    assert classified.status == "unsettled"
    assert classified.local_result == "ko"


def test_ld_outside_liberty_includes_the_point_that_also_touches_white():
    board = Board.from_ascii(RECT6_1_OL)
    extracted = extract_eyeshape_liberties(board, (0, 2))
    shared_looking = (0, 3)
    assert shared_looking in extracted.outside_points
    race = extract_race_liberties(board, (0, 2), (1, 3))
    # Capturing-race OL drops shared points. That quantity is unchanged.
    assert shared_looking in race.shared_points
    assert shared_looking not in race.black.outside_points


def test_ld_extractor_includes_the_sealed_corner_square_hole():
    board = Board.from_ascii(CORNER_SQUARE_FOUR)
    extracted = extract_eyeshape_liberties(board, (0, 2))
    assert extracted.eyespaces
    space = extracted.eyespaces[0]
    assert space.shape == "square four"
    assert space.location == "corner"
    assert space.empty == frozenset({(0, 0), (0, 1), (1, 0), (1, 1)})
    # 1-1 is not a liberty of the surrounding chain, but it is still eyespace.
    assert (0, 0) in extracted.eye_points
    classified = classify_points(space.empty, location="corner")
    assert classified.effective_liberties == 3


def test_q1_open_board_is_not_reported_as_a_48_point_eye():
    board = Board.from_ascii(Q1_SEKI_WITH_EYES)
    black = extract_eyeshape_liberties(board, (3, 0))
    white = extract_eyeshape_liberties(board, (2, 0))
    black_sizes = [space.size for space in black.eyespaces]
    white_sizes = [space.size for space in white.eyespaces]
    assert black_sizes, "Black seki group should still have its small eyes"
    assert white_sizes, "White seki group should still have its small eye"
    assert 48 not in black_sizes
    assert 49 not in white_sizes
    assert max(black_sizes) <= 6
    assert max(white_sizes) <= 6
    assert all(space.size == 1 for space in black.eyespaces)
    assert 1 in white_sizes


def test_one_stone_open_board_is_not_an_eyespace():
    board = Board.from_ascii(ONE_BLACK_STONE_OPEN_BOARD)
    extracted = extract_eyeshape_liberties(board, (0, 0))
    assert extracted.eyespaces == ()
    assert extracted.eye_points == frozenset()


def test_fully_enclosed_sixteen_point_cavity_is_still_an_eyespace():
    board = Board.from_ascii(ENCLOSED_FOUR_BY_FOUR)
    extracted = extract_eyeshape_liberties(board, (0, 0))
    sizes = [space.size for space in extracted.eyespaces]
    assert 16 in sizes
    space = next(space for space in extracted.eyespaces if space.size == 16)
    classified = classify_points(space.empty, location=space.location)
    assert classified.status == "alive"


def test_white_wall_territory_on_rectangular_eight_board_is_not_an_eye():
    """White's stones bound a 13-point three-edge region; that is open board."""
    board = Board.from_ascii(
        """
..X...
..XO.O
..XO..
..XO..
XXXO..
OOO...
"""
    )
    white = extract_eyeshape_liberties(board, (1, 3))
    assert all(space.size < 13 for space in white.eyespaces)
    black = extract_eyeshape_liberties(board, (0, 2))
    assert [space.size for space in black.eyespaces] == [8]
