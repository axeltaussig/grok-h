"""L&D extractor: enclosed eyespace and outside liberties for eye-shape killing.

Round 4 added this path because capturing-race exclusive OL is a different
quantity. These cases lock the L&D counts on the SL rectangular-six 1-OL
board and on a corner square four whose 1-1 point is a sealed hole.
`extract_race_liberties` is left unchanged.
"""

from exact_math.board import BLACK, Board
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
