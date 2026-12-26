"""Dots Go setup liberty counts from Sensei's Library diagrams.

The 2009 DotsGo diagrams are a 13×13 balanced setup: empty when
(row + col) is even, White on even rows, Black on odd rows. A centre
play connects to two setup stones and has 6 liberties. Side and corner
counts match the labelled a–f diagram. White's reply to a centre play
leaves both groups with 5 liberties, not the page's "3+2".
"""

from exact_math.board import BLACK, WHITE, Board


DOTS_GO_13 = """
.O.O.O.O.O.O.
X.X.X.X.X.X.X
.O.O.O.O.O.O.
X.X.X.X.X.X.X
.O.O.O.O.O.O.
X.X.X.X.X.X.X
.O.O.O.O.O.O.
X.X.X.X.X.X.X
.O.O.O.O.O.O.
X.X.X.X.X.X.X
.O.O.O.O.O.O.
X.X.X.X.X.X.X
.O.O.O.O.O.O.
"""


def _setup() -> Board:
    return Board.from_ascii(DOTS_GO_13)


def _libs_after(board: Board, row: int, col: int, color: int) -> int:
    nxt = board.play(row, col, color)
    assert nxt is not None
    return len(nxt.group_and_liberties(row, col)[1])


def test_balanced_setup_has_85_empty_points_and_42_stones_each():
    board = _setup()
    empty = sum(1 for p in board.points() if board.get(*p) == 0)
    black = sum(1 for p in board.points() if board.get(*p) == BLACK)
    white = sum(1 for p in board.points() if board.get(*p) == WHITE)
    assert board.size == 13
    assert empty == 85
    assert black == 42
    assert white == 42
    for row, col in board.points():
        occupied = board.get(row, col) != 0
        assert occupied == ((row + col) % 2 == 1)


def test_only_even_sum_points_are_playable_at_the_start():
    board = _setup()
    for row, col in board.points():
        black_ok = board.play(row, col, BLACK) is not None
        white_ok = board.play(row, col, WHITE) is not None
        playable = (row + col) % 2 == 0
        assert black_ok is playable
        assert white_ok is playable


def test_centre_play_has_six_liberties():
    board = _setup()
    black = board.play(6, 6, BLACK)
    white = board.play(6, 6, WHITE)
    assert black is not None and white is not None
    assert len(black.group_and_liberties(6, 6)[0]) == 3
    assert len(black.group_and_liberties(6, 6)[1]) == 6
    assert len(white.group_and_liberties(6, 6)[1]) == 6


def test_labelled_side_and_corner_liberty_counts():
    board = _setup()
    # a: corner, 2 liberties for both
    assert _libs_after(board, 0, 0, BLACK) == 2
    assert _libs_after(board, 0, 0, WHITE) == 2
    # b: top edge, Black 3, White 4
    assert _libs_after(board, 0, 2, BLACK) == 3
    assert _libs_after(board, 0, 2, WHITE) == 4
    # c: left edge, White 3, Black 4
    assert _libs_after(board, 2, 0, WHITE) == 3
    assert _libs_after(board, 2, 0, BLACK) == 4
    # d: either player 5
    assert _libs_after(board, 1, 1, BLACK) == 5
    assert _libs_after(board, 1, 1, WHITE) == 5
    # e: Black 6, White 5
    assert _libs_after(board, 1, 3, BLACK) == 6
    assert _libs_after(board, 1, 3, WHITE) == 5
    # f: reverse of e
    assert _libs_after(board, 3, 1, BLACK) == 5
    assert _libs_after(board, 3, 1, WHITE) == 6


def test_white_reply_to_centre_leaves_both_groups_with_five_liberties():
    """SL DotsGo says White's attack reduces both stones to 3+2.

    On this setup the two groups share two liberties and each keep five.
    """
    board = _setup().play(6, 6, BLACK)
    assert board is not None
    after = board.play(5, 5, WHITE)
    assert after is not None
    black_libs = after.group_and_liberties(6, 6)[1]
    white_libs = after.group_and_liberties(5, 5)[1]
    assert len(black_libs) == 5
    assert len(white_libs) == 5
    assert len(black_libs & white_libs) == 2
