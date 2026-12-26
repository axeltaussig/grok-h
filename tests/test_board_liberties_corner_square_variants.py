"""Corner square-four EL=3, including the other three corners and White.

Sensei's Library SquaredFour / BigEyesCanBeSmallInTheCorner: square four
anywhere except the corner has five liberties; in the corner it has three.
The existing extractor test covers Black in the upper-left only.
"""

import pytest

from exact_math.board import BLACK, WHITE, Board
from exact_math.board_liberties import extract_race_liberties, eye_liberties_for_space
from exact_math.eyes import infer_location


# SL SquaredFour "Dead, dead, dead": White owns the upper-left square four.
WHITE_CORNER_SQUARE_FOUR = """
..OX.....
..OX.....
OOOX.....
XXXX.....
.........
.........
.........
.........
.........
"""

# Mirror of the existing top-edge square four: enclosed on the bottom edge.
SIDE_SQUARE_FOUR_BOTTOM = """
.........
.........
...OOO...
.........
.........
.........
XXXXXX...
XX..XX...
XX..XX...
"""


def _black_corner_square(corner: str) -> tuple[str, tuple[int, int], tuple[int, int]]:
    grid = [["." for _ in range(9)] for _ in range(9)]
    if corner == "tl":
        walls = [(0, 2), (1, 2), (2, 0), (2, 1), (2, 2)]
        empties = {(0, 0), (0, 1), (1, 0), (1, 1)}
    elif corner == "tr":
        walls = [(0, 6), (1, 6), (2, 6), (2, 7), (2, 8)]
        empties = {(0, 7), (0, 8), (1, 7), (1, 8)}
    elif corner == "bl":
        walls = [(6, 0), (6, 1), (6, 2), (7, 2), (8, 2)]
        empties = {(7, 0), (7, 1), (8, 0), (8, 1)}
    elif corner == "br":
        walls = [(6, 6), (6, 7), (6, 8), (7, 6), (8, 6)]
        empties = {(7, 7), (7, 8), (8, 7), (8, 8)}
    else:
        raise ValueError(corner)
    for r, c in walls:
        grid[r][c] = "X"
    grid[4][4] = "O"
    grid[4][5] = "O"
    grid[5][4] = "O"
    diagram = "\n".join("".join(row) for row in grid)
    return diagram, walls[0], (4, 4), empties


@pytest.mark.parametrize("corner", ("tl", "tr", "bl", "br"))
def test_black_corner_square_four_is_three_liberties_in_every_corner(corner: str):
    diagram, black_seed, white_seed, empties = _black_corner_square(corner)
    board = Board.from_ascii(diagram)
    race = extract_race_liberties(board, black_seed, white_seed)
    assert race.black.eye_size == 4
    assert race.black.eyespaces[0].location == "corner"
    assert set(race.black.eyespaces[0].empty) == empties
    assert race.black.eye_liberties == 3
    assert race.black.small_eye
    assert not race.black.big_eye
    el, location, shape, notes = eye_liberties_for_space(empties, board_size=9)
    assert (el, location, shape) == (3, "corner", "square four")
    assert any("3 liberties, not 5" in note for note in notes)


def test_white_corner_square_four_from_sl_dead_dead_dead_is_three_liberties():
    board = Board.from_ascii(WHITE_CORNER_SQUARE_FOUR)
    race = extract_race_liberties(board, (3, 0), (2, 0))
    assert race.white.eye_size == 4
    assert set(race.white.eyespaces[0].empty) == {(0, 0), (0, 1), (1, 0), (1, 1)}
    assert race.white.eyespaces[0].location == "corner"
    assert race.white.eye_liberties == 3
    assert race.white.small_eye
    assert infer_location(race.white.eyespaces[0].empty, board.size) == "corner"


def test_white_centre_square_four_stays_five_liberties():
    diagram = """
.........
.........
..OOOO...
..O..O...
..O..O...
..OOOO...
.........
...XXX...
.........
"""
    board = Board.from_ascii(diagram)
    race = extract_race_liberties(board, (7, 3), (2, 2))
    assert race.white.eye_size == 4
    assert race.white.eyespaces[0].location == "center"
    assert race.white.eye_liberties == 5
    assert race.white.big_eye


def test_bottom_edge_square_four_stays_five_liberties():
    board = Board.from_ascii(SIDE_SQUARE_FOUR_BOTTOM)
    race = extract_race_liberties(board, (8, 0), (2, 3))
    assert race.black.eye_size == 4
    assert race.black.eyespaces[0].location == "edge"
    assert race.black.eye_liberties == 5
    assert race.black.big_eye


def test_corner_square_four_after_preventing_inner_eye_is_two_in_other_corners():
    diagram, black_seed, white_seed, empties = _black_corner_square("br")
    board = Board.from_ascii(diagram).with_cell(8, 8, BLACK)
    race = extract_race_liberties(board, black_seed, white_seed)
    remaining = empties - {(8, 8)}
    assert remaining <= set(race.black.eye_points) or race.black.eye_liberties == 2
    assert race.black.eye_liberties == 2
