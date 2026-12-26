"""Landman topological life and the Instant Eye Tester.

Naive “control 3 of 4 diagonals” false-eye tests miss two-headed dragons
and some seki-with-false-eyes. The Instant Eye Tester's path test is
built to catch those; Landman's iff-test says when a set of 1-point eyes
is topological life (and explicitly ignores seki-life).
"""

from __future__ import annotations

from dataclasses import dataclass

from exact_math.board import BLACK, EMPTY, WHITE, Board, Point, neighbors


@dataclass(frozen=True)
class EyeReport:
    point: Point
    owner: int
    orthogonal: tuple[Point, ...]
    naive_real: bool
    path_real: bool
    notes: tuple[str, ...]


@dataclass(frozen=True)
class TopologicalLife:
    alive: bool
    one_point_eyes: tuple[Point, ...]
    chains_reaching_two_eyes: tuple[frozenset[Point], ...]
    reason: str


def diagonal_neighbors(r: int, c: int, size: int) -> list[Point]:
    out: list[Point] = []
    for dr, dc in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < size and 0 <= nc < size:
            out.append((nr, nc))
    return out


def orthogonal_owner_stones(board: Board, eye: Point, owner: int) -> tuple[Point, ...]:
    r, c = eye
    stones = []
    for nr, nc in neighbors(r, c, board.size):
        if board.get(nr, nc) == owner:
            stones.append((nr, nc))
    return tuple(stones)


def is_one_point_eye(board: Board, eye: Point, owner: int) -> bool:
    if board.get(*eye) != EMPTY:
        return False
    r, c = eye
    adj = list(neighbors(r, c, board.size))
    if not adj:
        return False
    return all(board.get(nr, nc) == owner for nr, nc in adj)


def naive_diagonal_real_eye(board: Board, eye: Point, owner: int) -> bool:
    """Classic local test: owner must occupy at least 3 of 4 diagonals.

    On the edge / corner, every *existing* diagonal must be owned, which
    is the usual tightening of “3 of 4” when fewer than 4 exist.
    """
    if not is_one_point_eye(board, eye, owner):
        return False
    diags = diagonal_neighbors(*eye, board.size)
    if not diags:
        return True
    owned = sum(1 for p in diags if board.get(*p) == owner)
    needed = 3 if len(diags) == 4 else len(diags)
    return owned >= needed


def _path_step_neighbors(board: Board, point: Point, owner: int, forbidden: Point) -> list[Point]:
    """Solid connection or skip one empty, never through `forbidden`."""
    size = board.size
    reached: set[Point] = set()
    for nr, nc in neighbors(*point, size):
        if (nr, nc) == forbidden:
            continue
        value = board.get(nr, nc)
        if value == owner:
            reached.add((nr, nc))
        elif value == EMPTY:
            for n2r, n2c in neighbors(nr, nc, size):
                if (n2r, n2c) in {point, forbidden}:
                    continue
                if board.get(n2r, n2c) == owner:
                    reached.add((n2r, n2c))
    return list(reached)


def same_path_component(
    board: Board,
    start: Point,
    owner: int,
    forbidden: Point,
) -> set[Point]:
    seen: set[Point] = {start}
    stack = [start]
    while stack:
        current = stack.pop()
        for nxt in _path_step_neighbors(board, current, owner, forbidden):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def instant_eye_real(board: Board, eye: Point, owner: int) -> bool:
    """Instant Eye Tester: every pair in L is joined by a path that never
    passes through E. Peklak's correction (not only the first step).
    """
    if not is_one_point_eye(board, eye, owner):
        return False
    ring = orthogonal_owner_stones(board, eye, owner)
    if len(ring) < 2:
        return True
    origin = ring[0]
    component = same_path_component(board, origin, owner, forbidden=eye)
    return all(stone in component for stone in ring[1:])


def classify_one_point_eye(board: Board, eye: Point, owner: int) -> EyeReport:
    ring = orthogonal_owner_stones(board, eye, owner)
    naive = naive_diagonal_real_eye(board, eye, owner)
    path = instant_eye_real(board, eye, owner)
    notes: list[str] = []
    if path and not naive:
        notes.append(
            "path test real, naive diagonal false — two-headed-dragon / "
            "false-eye-life shape"
        )
    if naive and not path:
        notes.append(
            "naive diagonal real, path test false — the 3-of-4 test's "
            "blind spot in the other direction"
        )
    return EyeReport(eye, owner, ring, naive, path, tuple(notes))


def _owner_chains(board: Board, owner: int) -> list[frozenset[Point]]:
    return [group for group, _libs in board.groups(owner)]


def _chain_reaches_eye(board: Board, chain: frozenset[Point], eye: Point) -> bool:
    return any(p in chain for p in neighbors(*eye, board.size))


def topological_life(board: Board, owner: int) -> TopologicalLife:
    """Landman: alive iff more than one 1-point eye, and each chain that
    touches the eyespace reaches more than one of those eyes.

    Ignores seki-life. A single 1-point eye is never topological life.
    Two-headed dragon satisfies: the ring reaches both 1-point eyes both
    ways.
    """
    eyes = [
        (r, c)
        for r, c in board.points()
        if is_one_point_eye(board, (r, c), owner)
    ]
    if len(eyes) < 2:
        return TopologicalLife(
            False,
            tuple(eyes),
            (),
            "need more than one one-point eye",
        )
    chains = _owner_chains(board, owner)
    touching = []
    for chain in chains:
        reached = [eye for eye in eyes if _chain_reaches_eye(board, chain, eye)]
        if reached:
            touching.append((chain, reached))
    if not touching:
        return TopologicalLife(False, tuple(eyes), (), "no chain reaches an eye")
    good = []
    for chain, reached in touching:
        if len(reached) < 2:
            return TopologicalLife(
                False,
                tuple(eyes),
                (),
                "a chain reaches only one one-point eye",
            )
        good.append(chain)
    return TopologicalLife(
        True,
        tuple(eyes),
        tuple(good),
        "more than one one-point eye, each touching chain reaches more than one",
    )


COLOR_NAME = {BLACK: "black", WHITE: "white"}
