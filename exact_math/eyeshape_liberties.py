"""Eye-shape / life-and-death liberty extractor.

Capturing-race exclusive OL (`board_liberties.extract_race_liberties`) and
life-and-death outside liberties are different quantities. This module is
the second extraction path, for nakade and eye-shape killing:

- Eyespace = an empty region bounded by one colour's stones (and the
  board edge), with a real enclosure check. Interior empty points that
  the surrounding chain does not touch still belong to the eyespace.
  The capturing-race sealed-hole / exclusive-OL filter is not applied.
  Open-board empty is not an eyespace: a one-colour wall can cut off
  the opponent while the empty region still spans the board.
- L&D outside liberties = liberties of the surrounding chain that are
  not in the eyespace, including liberties that also touch the opponent.
  Capturing-race OL drops those shared points; L&D OL keeps them.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Iterable, Literal

from exact_math.board import EMPTY, Board, Point, empty_region, neighbors, surrounding_colors
from exact_math.eyes import classify_points, infer_location

Location = Literal["center", "edge", "corner"]

# Square nine in the corner has interior depth 2. Open-board regions
# behind a one-colour wall sit farther from any enclosing stone.
_MAX_EYESPACE_DEPTH = 3
# Named L&D shapes in this pipeline top out at square nine (9). A larger
# cavity can still be an eye when stones fully enclose it; a region this
# large that also leans on the board edge is territory / open board.
_LARGE_EYESPACE = 24


@dataclass(frozen=True)
class LDEyeSpace:
    """One enclosed empty region of a life-and-death group."""

    empty: frozenset[Point]
    size: int
    location: Location
    shape: str


@dataclass(frozen=True)
class EyeShapeLiberties:
    """Eyespaces and L&D outside liberties of one surrounding chain."""

    color: int
    group: frozenset[Point]
    eyespaces: tuple[LDEyeSpace, ...]
    eye_points: frozenset[Point]
    outside: int
    outside_points: frozenset[Point]
    physical_liberties: int
    notes: tuple[str, ...]


def extract_eyeshape_liberties(
    board: Board,
    owner: Point | Iterable[Point],
) -> EyeShapeLiberties:
    """Extract enclosed eyespaces and L&D outside liberties for `owner`.

    `owner` is a seed point or a set of points of one colour. Same-colour
    stones that also border a found eyespace are merged into the
    surrounding chain, so a split wall still reports one liberty count.
    """
    color, group = _owner_stones(board, owner)
    eyespaces = tuple(_enclosed_eyespaces(board, color, group))
    if eyespaces:
        group = _merge_surrounding_chain(board, color, group, eyespaces)

    eye_points: set[Point] = set()
    for space in eyespaces:
        eye_points.update(space.empty)

    libs = _liberties_of_stones(board, group)
    outside_points = frozenset(p for p in libs if p not in eye_points)
    notes = (
        "eyespace = empty region bounded by one colour, with enclosure and size checks; interior points the chain does not touch still belong to the eyespace",
        "open-board empty is not an eyespace, even when a one-colour wall keeps the opponent out",
        "L&D OL = chain liberties outside the eyespace, including liberties that touch the opponent",
    )
    return EyeShapeLiberties(
        color=color,
        group=group,
        eyespaces=eyespaces,
        eye_points=frozenset(eye_points),
        outside=len(outside_points),
        outside_points=outside_points,
        physical_liberties=len(libs),
        notes=notes,
    )


def _owner_stones(
    board: Board, spec: Point | Iterable[Point]
) -> tuple[int, frozenset[Point]]:
    if isinstance(spec, tuple) and len(spec) == 2 and isinstance(spec[0], int):
        seeds = [spec]
    else:
        seeds = list(spec)  # type: ignore[arg-type]
    if not seeds:
        raise ValueError("owner seed is empty")
    stones: set[Point] = set()
    color: int | None = None
    for seed in seeds:
        r, c = seed
        value = board.get(r, c)
        if value == EMPTY:
            raise ValueError(f"seed {seed} is empty")
        if color is None:
            color = value
        elif value != color:
            raise ValueError(f"seed {seed} is not colour {color}")
        group, _ = board.group_and_liberties(r, c)
        stones.update(group)
    assert color is not None
    return color, frozenset(stones)


def _liberties_of_stones(board: Board, stones: Iterable[Point]) -> frozenset[Point]:
    libs: set[Point] = set()
    for r, c in stones:
        for nr, nc in neighbors(r, c, board.size):
            if board.get(nr, nc) == EMPTY:
                libs.add((nr, nc))
    return frozenset(libs)


def _enclosed_eyespaces(
    board: Board, color: int, group: frozenset[Point]
) -> list[LDEyeSpace]:
    """Empty regions enclosed by `color`, excluding open-board territory."""
    seen: set[Point] = set()
    spaces: list[LDEyeSpace] = []
    group_set = set(group)
    for start in board.points():
        if start in seen or board.get(*start) != EMPTY:
            continue
        region = empty_region(board, start)
        seen.update(region)
        if not region:
            continue
        if not _is_enclosed_eyespace(board, region, color):
            continue
        if not _touches_group(board, region, group_set) and not _touches_color(
            board, region, color
        ):
            continue
        location = infer_location(region, board.size)
        classified = classify_points(region, location=location)
        spaces.append(
            LDEyeSpace(
                empty=frozenset(region),
                size=len(region),
                location=location,
                shape=classified.name,
            )
        )
    spaces.sort(key=lambda space: (min(space.empty), space.size))
    return spaces


def _is_enclosed_eyespace(board: Board, region: Iterable[Point], color: int) -> bool:
    """True when `region` is a real eyespace of `color`, not open board.

    Bounded by one colour is necessary but not sufficient: on a finite
    board a single wall can leave a huge empty region touching only that
    colour. An eyespace is a centre, side, or corner cavity whose points
    sit close to the enclosing stones.
    """
    region_set = set(region)
    if not region_set:
        return False
    if surrounding_colors(board, region_set) != {color}:
        return False
    edges = _board_edges_touched(region_set, board.size)
    # A real eye is centre (0 edges), side (1), or corner (2).
    if len(edges) >= 3:
        return False
    depth = _max_depth_to_owner_wall(board, region_set, color)
    if depth is None or depth > _MAX_EYESPACE_DEPTH:
        return False
    # Large regions that use the board edge as part of the "wall" are
    # open board. Fully stone-enclosed large cavities may still be eyes.
    if len(region_set) > _LARGE_EYESPACE and edges:
        return False
    # Even a stone-enclosed cavity cannot be most of the board.
    if len(region_set) * 2 >= board.size * board.size:
        return False
    return True


def _board_edges_touched(region: Iterable[Point], size: int) -> set[str]:
    edges: set[str] = set()
    for r, c in region:
        if r == 0:
            edges.add("top")
        if r == size - 1:
            edges.add("bottom")
        if c == 0:
            edges.add("left")
        if c == size - 1:
            edges.add("right")
    return edges


def _max_depth_to_owner_wall(
    board: Board, region: set[Point], color: int
) -> int | None:
    """Max steps through `region` from any point to a bordering `color` stone."""
    dist: dict[Point, int] = {}
    queue: deque[Point] = deque()
    for r, c in region:
        if any(board.get(nr, nc) == color for nr, nc in neighbors(r, c, board.size)):
            dist[(r, c)] = 0
            queue.append((r, c))
    if not dist:
        return None
    while queue:
        r, c = queue.popleft()
        for nr, nc in neighbors(r, c, board.size):
            nxt = (nr, nc)
            if nxt in region and nxt not in dist:
                dist[nxt] = dist[(r, c)] + 1
                queue.append(nxt)
    if len(dist) != len(region):
        return None
    return max(dist.values())


def _touches_group(board: Board, region: Iterable[Point], group: set[Point]) -> bool:
    region_set = set(region)
    for r, c in region_set:
        for nb in neighbors(r, c, board.size):
            if nb in group:
                return True
    return False


def _touches_color(board: Board, region: Iterable[Point], color: int) -> bool:
    region_set = set(region)
    for r, c in region_set:
        for nb in neighbors(r, c, board.size):
            if nb not in region_set and board.get(*nb) == color:
                return True
    return False


def _merge_surrounding_chain(
    board: Board,
    color: int,
    group: frozenset[Point],
    eyespaces: tuple[LDEyeSpace, ...],
) -> frozenset[Point]:
    """Add same-colour stones that border any of the enclosed eyespaces."""
    stones = set(group)
    eye_points: set[Point] = set()
    for space in eyespaces:
        eye_points.update(space.empty)
    for other, _ in board.groups(color):
        if other & stones:
            continue
        if _touches_group(board, eye_points, set(other)):
            stones.update(other)
    return frozenset(stones)
