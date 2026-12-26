"""Landman topological life and the Instant Eye Tester.

Naive “control 3 of 4 diagonals” false-eye tests miss two-headed dragons
and seki-with-false-eyes. The Instant Eye Tester decides a 1-point eye
by paths among the orthogonal surrounding stones. Peklak’s correction is
load-bearing: the path must never pass through the eye, not merely avoid
it on the first step.

Landman’s iff-test: a group is topologically alive iff its chains surround
more than one one-point eye and each chain reaches more than one of those
eyes. Seki-life is outside that definition.
"""

from __future__ import annotations

from dataclasses import dataclass

from exact_math.board import EMPTY, Board, Point, neighbors


@dataclass(frozen=True)
class EyeReport:
    point: Point
    owner: int
    orthogonal: tuple[Point, ...]
    naive_real: bool
    path_real: bool
    notes: tuple[str, ...]


@dataclass(frozen=True)
class TopologicalGroup:
    alive: bool
    chains: tuple[frozenset[Point], ...]
    one_point_eyes: tuple[Point, ...]
    reason: str


@dataclass(frozen=True)
class TopologicalLife:
    alive: bool
    one_point_eyes: tuple[Point, ...]
    chains_reaching_two_eyes: tuple[frozenset[Point], ...]
    reason: str
    groups: tuple[TopologicalGroup, ...] = ()


def diagonal_neighbors(r: int, c: int, size: int) -> list[Point]:
    out: list[Point] = []
    for dr, dc in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < size and 0 <= nc < size:
            out.append((nr, nc))
    return out


def orthogonal_owner_stones(board: Board, eye: Point, owner: int) -> tuple[Point, ...]:
    stones = []
    for nr, nc in neighbors(*eye, board.size):
        if board.get(nr, nc) == owner:
            stones.append((nr, nc))
    return tuple(stones)


def is_one_point_eye(board: Board, eye: Point, owner: int) -> bool:
    """Empty point whose every on-board orthogonal neighbour is `owner`."""
    if board.get(*eye) != EMPTY:
        return False
    adj = list(neighbors(*eye, board.size))
    if not adj:
        return False
    return all(board.get(nr, nc) == owner for nr, nc in adj)


def naive_diagonal_real_eye(board: Board, eye: Point, owner: int) -> bool:
    """Classic local test: owner must occupy at least 3 of 4 diagonals.

    On the edge / corner, every existing diagonal must be owned, which is
    the usual tightening of “3 of 4” when fewer than 4 diagonals exist.
    """
    if not is_one_point_eye(board, eye, owner):
        return False
    diags = diagonal_neighbors(*eye, board.size)
    if not diags:
        return True
    owned = sum(1 for p in diags if board.get(*p) == owner)
    needed = 3 if len(diags) == 4 else len(diags)
    return owned >= needed


def _path_step_neighbors(
    board: Board,
    point: Point,
    owner: int,
    forbidden: Point | None,
) -> list[Point]:
    """Solid connection, or skip one empty, never landing on `forbidden`."""
    size = board.size
    reached: set[Point] = set()
    for nr, nc in neighbors(*point, size):
        if forbidden is not None and (nr, nc) == forbidden:
            continue
        value = board.get(nr, nc)
        if value == owner:
            reached.add((nr, nc))
        elif value == EMPTY:
            for n2r, n2c in neighbors(nr, nc, size):
                dest = (n2r, n2c)
                if dest == point:
                    continue
                if forbidden is not None and dest == forbidden:
                    continue
                if board.get(n2r, n2c) == owner:
                    reached.add(dest)
    return list(reached)


def path_component(
    board: Board,
    start: Point,
    owner: int,
    forbidden: Point | None = None,
) -> set[Point]:
    """Owner stones joined to `start` by Instant Eye Tester paths."""
    if board.get(*start) != owner:
        return set()
    seen: set[Point] = {start}
    stack = [start]
    while stack:
        current = stack.pop()
        for nxt in _path_step_neighbors(board, current, owner, forbidden):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def path_connected(
    board: Board,
    start: Point,
    goal: Point,
    owner: int,
    forbidden: Point | None = None,
) -> bool:
    return goal in path_component(board, start, owner, forbidden)


def instant_eye_real(board: Board, eye: Point, owner: int) -> bool:
    """Instant Eye Tester with Peklak’s correction.

    Let L be the owner stones orthogonally adjacent to the 1-point eye E.
    E is real iff every pair in L is joined by a path that never passes
    through E. Paths are solid connections or skips over one empty.
    """
    if not is_one_point_eye(board, eye, owner):
        return False
    ring = orthogonal_owner_stones(board, eye, owner)
    if len(ring) < 2:
        return True
    component = path_component(board, ring[0], owner, forbidden=eye)
    return all(stone in component for stone in ring[1:])


def _first_step_component(
    board: Board,
    start: Point,
    owner: int,
    eye: Point,
) -> set[Point]:
    """Paths from `start` that may not enter `eye` on the first step only."""
    seen: set[Point] = {start}
    stack: list[Point] = []
    for nxt in _path_step_neighbors(board, start, owner, forbidden=eye):
        if nxt not in seen:
            seen.add(nxt)
            stack.append(nxt)
    while stack:
        current = stack.pop()
        for nxt in _path_step_neighbors(board, current, owner, forbidden=None):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def instant_eye_real_first_step_only(board: Board, eye: Point, owner: int) -> bool:
    """Broken variant: ban E only as the first skip from a stone in L.

    Peklak’s “One real eye ???” diagram is real under this rule and false
    under the corrected tester. Used only to prove the blind spot.
    """
    if not is_one_point_eye(board, eye, owner):
        return False
    ring = orthogonal_owner_stones(board, eye, owner)
    if len(ring) < 2:
        return True
    for i, start in enumerate(ring):
        reachable = _first_step_component(board, start, owner, eye)
        if any(other not in reachable for other in ring[i + 1 :]):
            return False
    return True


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
    if (not path) and instant_eye_real_first_step_only(board, eye, owner):
        notes.append(
            "first-step-only path ban calls this real; Peklak never-through-E "
            "calls it false"
        )
    return EyeReport(eye, owner, ring, naive, path, tuple(notes))


def one_point_eyes(board: Board, owner: int) -> tuple[Point, ...]:
    return tuple(
        (r, c) for r, c in board.points() if is_one_point_eye(board, (r, c), owner)
    )


def _owner_chains(board: Board, owner: int) -> list[frozenset[Point]]:
    return [group for group, _libs in board.groups(owner)]


def _chain_reaches_eye(board: Board, chain: frozenset[Point], eye: Point) -> bool:
    return any(p in chain for p in neighbors(*eye, board.size))


def _find(parent: list[int], i: int) -> int:
    while parent[i] != i:
        parent[i] = parent[parent[i]]
        i = parent[i]
    return i


def _union(parent: list[int], a: int, b: int) -> None:
    ra, rb = _find(parent, a), _find(parent, b)
    if ra != rb:
        parent[rb] = ra


def topological_groups(board: Board, owner: int) -> tuple[TopologicalGroup, ...]:
    """Partition owner chains into groups linked by shared 1-point eyes."""
    eyes = one_point_eyes(board, owner)
    chains = _owner_chains(board, owner)
    if not chains:
        return ()
    parent = list(range(len(chains)))
    eye_chains: dict[Point, list[int]] = {eye: [] for eye in eyes}
    for i, chain in enumerate(chains):
        for eye in eyes:
            if _chain_reaches_eye(board, chain, eye):
                eye_chains[eye].append(i)
    for members in eye_chains.values():
        for other in members[1:]:
            _union(parent, members[0], other)

    clusters: dict[int, list[int]] = {}
    for i in range(len(chains)):
        clusters.setdefault(_find(parent, i), []).append(i)

    groups: list[TopologicalGroup] = []
    for members in clusters.values():
        cluster_chains = tuple(chains[i] for i in members)
        cluster_eyes = tuple(
            eye
            for eye in eyes
            if any(_chain_reaches_eye(board, chain, eye) for chain in cluster_chains)
        )
        touching = [
            chain
            for chain in cluster_chains
            if any(_chain_reaches_eye(board, chain, eye) for eye in cluster_eyes)
        ]
        if len(cluster_eyes) < 2:
            groups.append(
                TopologicalGroup(
                    False,
                    cluster_chains,
                    cluster_eyes,
                    "need more than one one-point eye",
                )
            )
            continue
        weak = [
            chain
            for chain in touching
            if sum(1 for eye in cluster_eyes if _chain_reaches_eye(board, chain, eye))
            < 2
        ]
        if weak:
            groups.append(
                TopologicalGroup(
                    False,
                    cluster_chains,
                    cluster_eyes,
                    "a chain reaches only one one-point eye",
                )
            )
            continue
        groups.append(
            TopologicalGroup(
                True,
                cluster_chains,
                cluster_eyes,
                "more than one one-point eye, each chain reaches more than one",
            )
        )
    return tuple(groups)


def topological_life(board: Board, owner: int) -> TopologicalLife:
    """Landman: alive iff more than one 1-point eye, and each chain of the
    group reaches more than one of those eyes.

    Evaluated per group (chains linked by shared 1-point eyes), so a
    one-eye group elsewhere on the board does not kill a two-eye group.
    Ignores seki-life. A single 1-point eye is never topological life.
    Two-headed dragon satisfies: each ring chain reaches both eyes.
    """
    eyes = one_point_eyes(board, owner)
    groups = topological_groups(board, owner)
    alive_groups = [g for g in groups if g.alive]
    if alive_groups:
        chains = tuple(
            chain for group in alive_groups for chain in group.chains
        )
        return TopologicalLife(
            True,
            eyes,
            chains,
            "more than one one-point eye, each touching chain reaches more than one",
            groups,
        )
    if len(eyes) < 2:
        reason = "need more than one one-point eye"
    elif any(g.reason == "a chain reaches only one one-point eye" for g in groups):
        reason = "a chain reaches only one one-point eye"
    elif not groups:
        reason = "no chain reaches an eye"
    else:
        reason = groups[0].reason
    return TopologicalLife(False, eyes, (), reason, groups)
