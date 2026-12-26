"""Landman topological life and Instant Eye Tester counterexamples.

The hard cases are the ones where “control 3 of 4 diagonals” is wrong:
Two-Headed Dragon, seki with a false-looking eye, and Peklak’s
never-through-E correction. Diagrams follow Sensei’s Library.
"""

from exact_math.board import BLACK, Board, neighbors
from exact_math.topology import (
    classify_one_point_eye,
    diagonal_neighbors,
    instant_eye_real,
    instant_eye_real_first_step_only,
    is_one_point_eye,
    naive_diagonal_real_eye,
    one_point_eyes,
    path_connected,
    topological_life,
)


def square_board(diagram: str) -> Board:
    rows = [row.strip() for row in diagram.strip("\n").splitlines() if row.strip()]
    size = max(len(rows), max(len(row) for row in rows))
    padded = [row.ljust(size, ".") for row in rows]
    while len(padded) < size:
        padded.append("." * size)
    return Board.from_ascii("\n".join(padded))


# Happy-path two-eye formation. Both tests agree the eyes are real.
REAL_TWO_EYES = """
XXXXX
X.XXX
XX.XX
XXXXX
XXXXX
"""

# Local false eye: isolated east stone, two opponent diagonals, no path
# around E. Naive and path tests both say false.
FALSE_EYE = """
XXOOO
X.XOO
XXOOO
OOOOO
OOOOO
"""

# Sensei's Library Two-Headed Dragon, Example 1. Black rings a living
# white group. Each 1-point eye has only two owned diagonals.
TWO_HEADED_DRAGON = """
.OOO....
OXXOOOO.
OX.XXXOO
OXXOOXXO
OXOO.OXO
OXO.OOXO
OXXOOXXO
OOXXX.XO
.OOOOXXO
....OOO.
"""

# Four-headed dragon: four corner eyes, each with the only diagonal
# occupied by White. Naive corner test fails; the ring still connects.
FOUR_HEADED_DRAGON = """
.XXXXX.
XOOOOOX
XO...OX
XO...OX
XO...OX
XOOOOOX
.XXXXX.
"""

# Sensei's Library Seki with false eyes. Marked empty at (2,2) looks
# false under 3-of-4 (White on one diagonal, empty on another) but the
# surrounding black stones path-connect without going through the eye.
SEKI_WITH_FALSE_EYE = """
.XXOO.
OOXXO.
.X.XO.
XXX.O.
OOOO..
.....O
"""

# Instant Eye Tester / Peklak: “One real eye ???”
# Two black chains meet at E. A first-step-only ban still lets a path
# leave L the long way and jump E later. Never-through-E splits L.
PEKLAK_NEVER_THROUGH_E = """
.OOOO
OOXXO
OX.XO
OXXOO
OOOO.
"""

# Instant Eye Tester “Two real eyes”: corner + centre, both fail 3-of-4
# / edge-diagonal, both pass the path test.
IET_TWO_REAL_EYES = """
.XXO
X.XO
XXO.
OO..
"""

# Instant Eye Tester “One real eye”: centre eye is a true false eye
# (east stone cut off); corner eye is path-real.
IET_ONE_REAL_EYE = """
.XOO
X.XO
XXO.
OO..
"""

SINGLE_EYE = """
XXXXX
XXXXX
XX.XX
XXXXX
XXXXX
"""

# Two independent groups: one with two real eyes, one with a single eye.
# Board-wide Landman must not let the one-eye group kill the live group.
TWO_GROUPS_ONE_LIVE = """
XXXXX....
X.XXX....
XX.XX....
XXXXX....
XXXXX....
.........
....XXXXX
....XX.XX
....XXXXX
"""


def test_naive_and_path_agree_on_a_real_one_point_eye():
    board = square_board(REAL_TWO_EYES)
    for eye in ((1, 1), (2, 2)):
        assert naive_diagonal_real_eye(board, eye, BLACK)
        assert instant_eye_real(board, eye, BLACK)
        report = classify_one_point_eye(board, eye, BLACK)
        assert report.naive_real and report.path_real
    life = topological_life(board, BLACK)
    assert life.alive
    assert set(life.one_point_eyes) == {(1, 1), (2, 2)}


def test_naive_and_path_agree_on_a_local_false_eye():
    board = square_board(FALSE_EYE)
    eye = (1, 1)
    assert is_one_point_eye(board, eye, BLACK)
    assert not naive_diagonal_real_eye(board, eye, BLACK)
    assert not instant_eye_real(board, eye, BLACK)
    # Isolated east stone is a chain that reaches only this eye.
    life = topological_life(board, BLACK)
    assert not life.alive


def test_two_headed_dragon_is_the_naive_diagonal_blind_spot():
    board = square_board(TWO_HEADED_DRAGON)
    eyes = one_point_eyes(board, BLACK)
    assert set(eyes) == {(2, 2), (7, 5)}
    for eye in eyes:
        report = classify_one_point_eye(board, eye, BLACK)
        assert not report.naive_real, "3-of-4 test must call these false"
        assert report.path_real, "path test must call these real"
        assert report.notes
        diags = diagonal_neighbors(*eye, board.size)
        owned = sum(1 for p in diags if board.get(*p) == BLACK)
        assert owned == 2, "two-headed dragon eyes own only 2 of 4 diagonals"
    life = topological_life(board, BLACK)
    assert life.alive
    for chain in life.chains_reaching_two_eyes:
        reached = [
            eye
            for eye in eyes
            if any(p in chain for p in neighbors(*eye, board.size))
        ]
        assert len(reached) >= 2


def test_four_headed_dragon_corner_eyes_fail_naive_and_pass_path():
    board = square_board(FOUR_HEADED_DRAGON)
    eyes = one_point_eyes(board, BLACK)
    assert set(eyes) == {(0, 0), (0, 6), (6, 0), (6, 6)}
    for eye in eyes:
        assert not naive_diagonal_real_eye(board, eye, BLACK)
        assert instant_eye_real(board, eye, BLACK)
    assert topological_life(board, BLACK).alive


def test_seki_with_false_looking_eye_fails_naive_but_path_connects():
    board = square_board(SEKI_WITH_FALSE_EYE)
    eye = (2, 2)
    assert is_one_point_eye(board, eye, BLACK)
    report = classify_one_point_eye(board, eye, BLACK)
    assert not report.naive_real, "3-of-4 / diagonal count calls this false"
    assert report.path_real, "surrounding stones connect without passing through E"
    # Landman ignores seki-life: one 1-point eye is not topological life.
    life = topological_life(board, BLACK)
    assert not life.alive
    assert life.one_point_eyes == (eye,)


def test_peklak_never_through_e_is_not_the_first_step_ban():
    board = square_board(PEKLAK_NEVER_THROUGH_E)
    eye = (2, 2)
    report = classify_one_point_eye(board, eye, BLACK)
    assert not report.naive_real
    assert not instant_eye_real(board, eye, BLACK)
    assert instant_eye_real_first_step_only(board, eye, BLACK), (
        "if E is banned only on the first step, a path can leave L and "
        "jump E later, falsely calling this a real eye"
    )
    # Opposite stones of L sit on different chains. They connect only if
    # the path is allowed to jump through E.
    north, south = (1, 2), (3, 2)
    assert north in report.orthogonal and south in report.orthogonal
    assert path_connected(board, north, south, BLACK, forbidden=None)
    assert not path_connected(board, north, south, BLACK, forbidden=eye)
    assert any("Peklak" in note or "never-through-E" in note for note in report.notes)


def test_instant_eye_tester_two_real_eyes_diagram():
    board = square_board(IET_TWO_REAL_EYES)
    eyes = one_point_eyes(board, BLACK)
    assert set(eyes) == {(0, 0), (1, 1)}
    for eye in eyes:
        assert not naive_diagonal_real_eye(board, eye, BLACK)
        assert instant_eye_real(board, eye, BLACK)
    assert topological_life(board, BLACK).alive


def test_instant_eye_tester_one_real_eye_diagram():
    board = square_board(IET_ONE_REAL_EYE)
    corner, centre = (0, 0), (1, 1)
    assert instant_eye_real(board, corner, BLACK)
    assert not naive_diagonal_real_eye(board, centre, BLACK)
    assert not instant_eye_real(board, centre, BLACK)
    # Isolated stone at the east of the centre eye reaches only that eye.
    assert not topological_life(board, BLACK).alive


def test_single_one_point_eye_is_not_topological_life():
    board = square_board(SINGLE_EYE)
    life = topological_life(board, BLACK)
    assert not life.alive
    assert life.one_point_eyes == ((2, 2),)


def test_landman_is_per_group_not_board_wide():
    board = square_board(TWO_GROUPS_ONE_LIVE)
    life = topological_life(board, BLACK)
    assert life.alive
    alive = [g for g in life.groups if g.alive]
    dead = [g for g in life.groups if not g.alive]
    assert len(alive) == 1
    assert set(alive[0].one_point_eyes) == {(1, 1), (2, 2)}
    assert any((7, 6) in g.one_point_eyes for g in dead)


def test_path_skip_one_empty_and_solid_connection():
    solid = square_board("XXXXX\n.....\n.....\n.....\n.....")
    assert path_connected(solid, (0, 0), (0, 4), BLACK)
    skip = square_board("XX.XX\n.....\n.....\n.....\n.....")
    assert path_connected(skip, (0, 0), (0, 4), BLACK)
    gap = square_board("XX..X\n.....\n.....\n.....\n.....")
    assert not path_connected(gap, (0, 0), (0, 4), BLACK)


def test_path_is_symmetric_when_eye_is_always_forbidden():
    board = square_board(TWO_HEADED_DRAGON)
    eye = (2, 2)
    ring = classify_one_point_eye(board, eye, BLACK).orthogonal
    for a in ring:
        for b in ring:
            assert path_connected(board, a, b, BLACK, forbidden=eye) == path_connected(
                board, b, a, BLACK, forbidden=eye
            )
