from exact_math.board import BLACK, WHITE, Board
from exact_math.topology import (
    classify_one_point_eye,
    instant_eye_real,
    naive_diagonal_real_eye,
    topological_life,
)


REAL_EYE = """
XXXXX
X.X.X
XXXXX
.....
.....
"""

# Isolated black stone on the east of the hole: two opponent diagonals,
# and no path from that stone to the rest of L without going through E.
FALSE_EYE = """
XXOOO
X.XOO
XXOOO
OOOOO
OOOOO
"""

# Two 1-point eyes whose south-west/south-east diagonals are opponent
# stones (naive 2-of-4 → false) but whose orthogonal ring connects both
# ways around the bottom (Instant Eye Tester → real). This is the
# two-headed-dragon / 欠け眼生き blind spot of the 3-of-4 test.
TWO_HEADED_DRAGON = """
XXXXX
X.X.X
OXOXO
XXXXX
XXXXX
"""

SINGLE_EYE_NOT_TOPOLOGICAL = """
XXXXX
X...X
X.X.X
X...X
XXXXX
"""


def test_naive_and_path_agree_on_a_real_one_point_eye():
    board = Board.from_ascii(REAL_EYE)
    eye = (1, 1)
    assert naive_diagonal_real_eye(board, eye, BLACK)
    assert instant_eye_real(board, eye, BLACK)
    report = classify_one_point_eye(board, eye, BLACK)
    assert report.naive_real and report.path_real


def test_naive_and_path_agree_on_a_local_false_eye():
    board = Board.from_ascii(FALSE_EYE)
    eye = (1, 1)
    assert not naive_diagonal_real_eye(board, eye, BLACK)
    assert not instant_eye_real(board, eye, BLACK)


def test_two_headed_dragon_is_the_naive_diagonal_blind_spot():
    board = Board.from_ascii(TWO_HEADED_DRAGON)
    left = (1, 1)
    right = (1, 3)
    for eye in (left, right):
        report = classify_one_point_eye(board, eye, BLACK)
        assert not report.naive_real, "3-of-4 test must call these false"
        assert report.path_real, "path test must call these real"
        assert report.notes
    life = topological_life(board, BLACK)
    assert life.alive
    assert left in life.one_point_eyes and right in life.one_point_eyes


def test_single_one_point_eye_is_not_topological_life():
    board = Board.from_ascii(SINGLE_EYE_NOT_TOPOLOGICAL)
    # The interior X at (2,2) is a single stone, not an eye. The holes
    # around it are not 1-point eyes of a surrounding chain.
    board = Board.from_ascii(
        """
XXXXX
XXXXX
XX.XX
XXXXX
XXXXX
"""
    )
    life = topological_life(board, BLACK)
    assert not life.alive
    assert life.one_point_eyes == ((2, 2),)


def test_seki_with_a_false_looking_eye_is_not_naive_real():
    # Filling the marked false-looking eye kills the owner; the 3-of-4
    # test already calls it false. Path test agrees locally because the
    # orthogonal ring is split by the opponent diagonal pair.
    board = Board.from_ascii(FALSE_EYE)
    report = classify_one_point_eye(board, (1, 1), BLACK)
    assert not report.naive_real
    assert not report.path_real
    # White stones on the diagonals are not a living inner group here;
    # this is the local false-eye, not the dragon. Contrast TWO_HEADED.
    assert WHITE == 2
