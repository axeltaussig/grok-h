"""Board liberty, capture, suicide, ko, and capture-two fixtures.

Sensei's Library *Liberty - introductory*, *Ko*, and *Ko - Introductory*:

- a corner stone has 2 liberties, an edge stone 3, a centre stone 4;
- diagonal contact is not a liberty;
- one liberty is atari; zero liberties is capture;
- suicide is illegal;
- a one-stone capture-recapture is ko, and immediate recapture is legal
  on this board because `Board.play` does not implement the ko rule;
- capture two, recapture one is not ko, and immediate recapture stays legal.
"""

from exact_math.board import BLACK, WHITE, Board
from exact_math.libgame import LibState, apply_fill_shared, terminal_outcome
from exact_math.libgame import Outcome


# Textbook ko. White (1,1) has one liberty at (1,2). Black takes there
# and is left with one liberty at (1,1).
KO = """
.XO.
XO.O
.XO.
....
"""

# Capture two, recapture one. White at (0,0) takes Black (0,1) and (0,2).
# Black can immediately retake at (0,1). The board does not restore.
CAPTURE_TWO = """
.XXO.
XOOX.
.XXO.
.....
.....
"""

CLASSIC_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""


def test_introductory_liberty_counts_corner_edge_centre():
    corner = Board.empty(5).play(0, 0, BLACK)
    edge = Board.empty(5).play(0, 2, BLACK)
    centre = Board.empty(5).play(2, 2, BLACK)
    assert corner is not None and edge is not None and centre is not None
    assert len(corner.group_and_liberties(0, 0)[1]) == 2
    assert len(edge.group_and_liberties(0, 2)[1]) == 3
    assert len(centre.group_and_liberties(2, 2)[1]) == 4


def test_diagonal_contact_is_not_a_liberty():
    board = Board.empty(5).play(2, 2, BLACK)
    assert board is not None
    board = board.play(1, 1, WHITE)
    assert board is not None
    assert len(board.group_and_liberties(2, 2)[1]) == 4


def test_atari_then_capture_removes_the_stone():
    board = Board.from_ascii(
        """
.X.
XOX
...
"""
    )
    group, liberties = board.group_and_liberties(1, 1)
    assert group == frozenset({(1, 1)})
    assert liberties == frozenset({(2, 1)})
    captured = board.play(2, 1, BLACK)
    assert captured is not None
    assert captured.get(1, 1) == 0


def test_suicide_is_illegal():
    board = Board.from_ascii(
        """
.O.
O.O
.O.
"""
    )
    assert board.play(1, 1, BLACK) is None


def test_occupied_point_and_off_board_are_illegal():
    board = Board.empty(5).play(2, 2, BLACK)
    assert board is not None
    assert board.play(2, 2, WHITE) is None
    assert board.play(-1, 0, WHITE) is None
    assert board.play(5, 0, WHITE) is None


def test_immediate_ko_recapture_is_legal_on_this_board():
    """SL ko rule forbids this. Board.play currently allows it."""
    board = Board.from_ascii(KO)
    taken = board.play(1, 2, BLACK)
    assert taken is not None
    assert taken.get(1, 1) == 0
    recapture = taken.play(1, 1, WHITE)
    assert recapture is not None
    assert recapture.cells == board.cells


def test_capture_two_recapture_one_is_legal_and_does_not_restore():
    board = Board.from_ascii(CAPTURE_TWO)
    taken = board.play(0, 0, WHITE)
    assert taken is not None
    assert taken.get(0, 1) == 0
    assert taken.get(0, 2) == 0
    recapture = taken.play(0, 1, BLACK)
    assert recapture is not None
    assert recapture.get(0, 0) == 0
    assert recapture.cells != board.cells


def test_filling_the_last_shared_liberty_captures_on_the_board():
    board = Board.from_ascii(CLASSIC_SEKI)
    after_black = board.play(2, 2, BLACK)
    assert after_black is not None
    after_white = after_black.play(2, 3, WHITE)
    assert after_white is not None
    assert sum(1 for p in after_white.points() if after_white.get(*p) == BLACK) == 0
    assert sum(1 for p in after_white.points() if after_white.get(*p) == WHITE) == 9


def test_libgame_last_shared_fill_captures_even_when_mover_hits_zero():
    state = LibState(black_excl=0, white_excl=0, shared=1, to_move=BLACK)
    after = apply_fill_shared(state)
    assert after is not None
    assert after.captured == WHITE
    assert terminal_outcome(after) == Outcome.BLACK_WIN
