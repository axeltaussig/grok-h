"""Path-component helpers and Landman group partitions.

These sit beside the Instant Eye Tester suites. They cover ring stones,
forbidden-eye paths, empty-board groups, and a two-eye group next to a
disconnected one-eye group.
"""

from exact_math.board import BLACK, WHITE, Board
from exact_math.topology import (
    instant_eye_real,
    is_one_point_eye,
    one_point_eyes,
    orthogonal_owner_stones,
    path_component,
    path_connected,
    topological_groups,
    topological_life,
)


TWO_EYES = """
XXXXX
X.XXX
XX.XX
XXXXX
XXXXX
"""

CORNER_EYE = """
.XXXX
XXXXX
XXXXX
.....
.....
"""

FALSE_EYE = """
XXOOO
X.XOO
XXOOO
OOOOO
OOOOO
"""

TWO_EYE_PLUS_ONE_EYE = """
XXXXX....
X.XXX....
XX.XX....
XXXXX....
.........
....XXXXX
....XX.XX
....XXXXX
....XXXXX
"""


def test_orthogonal_owner_stones_on_an_interior_eye_are_the_four_ring_points():
    board = Board.from_ascii(TWO_EYES)
    ring = orthogonal_owner_stones(board, (1, 1), BLACK)
    assert set(ring) == {(0, 1), (1, 0), (1, 2), (2, 1)}
    assert orthogonal_owner_stones(board, (1, 1), WHITE) == ()


def test_corner_eye_ring_has_two_on_board_stones():
    board = Board.from_ascii(CORNER_EYE)
    ring = orthogonal_owner_stones(board, (0, 0), BLACK)
    assert set(ring) == {(0, 1), (1, 0)}
    assert is_one_point_eye(board, (0, 0), BLACK)
    assert instant_eye_real(board, (0, 0), BLACK)


def test_path_component_is_empty_when_the_start_is_not_the_owner():
    board = Board.from_ascii(TWO_EYES)
    assert path_component(board, (1, 1), BLACK) == set()
    assert path_component(board, (0, 0), WHITE) == set()


def test_forbidden_eye_does_not_block_a_solid_two_eye_connection():
    board = Board.from_ascii(TWO_EYES)
    start = (0, 1)
    goal = (2, 1)
    assert path_connected(board, start, goal, BLACK)
    assert path_connected(board, start, goal, BLACK, forbidden=(1, 1))
    component = path_component(board, start, BLACK, forbidden=(1, 1))
    assert (1, 1) not in component
    assert goal in component


def test_false_eye_ring_is_not_path_connected_around_the_eye():
    board = Board.from_ascii(FALSE_EYE)
    eye = (1, 1)
    assert is_one_point_eye(board, eye, BLACK)
    ring = orthogonal_owner_stones(board, eye, BLACK)
    assert len(ring) >= 2
    assert instant_eye_real(board, eye, BLACK) is False
    start = ring[0]
    component = path_component(board, start, BLACK, forbidden=eye)
    assert any(stone not in component for stone in ring[1:])


def test_empty_board_has_no_topological_groups():
    assert topological_groups(Board.empty(4), BLACK) == ()
    assert topological_groups(Board.empty(4), WHITE) == ()


def test_two_eye_group_stays_alive_beside_a_disconnected_one_eye_group():
    board = Board.from_ascii(TWO_EYE_PLUS_ONE_EYE)
    eyes = set(one_point_eyes(board, BLACK))
    assert eyes == {(1, 1), (2, 2), (6, 6)}
    groups = topological_groups(board, BLACK)
    alive = [group for group in groups if group.alive]
    dead = [group for group in groups if not group.alive]
    assert len(alive) == 1
    assert set(alive[0].one_point_eyes) == {(1, 1), (2, 2)}
    assert any(group.one_point_eyes == ((6, 6),) or set(group.one_point_eyes) == {(6, 6)} for group in dead)
    life = topological_life(board, BLACK)
    assert life.alive is True
    assert set(life.one_point_eyes) == eyes
