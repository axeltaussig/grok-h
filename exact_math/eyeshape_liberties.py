"""Eye-shape / life-and-death liberty extractor.

Capturing-race exclusive OL (`board_liberties.extract_race_liberties`) and
life-and-death outside liberties are different quantities. This module is
the second extraction path, for nakade and eye-shape killing:

- Eyespace = any enclosed empty region. Interior empty points that the
  surrounding chain does not touch still belong to the eyespace. The
  capturing-race sealed-hole / exclusive-OL filter is not applied.
- L&D outside liberties = liberties of the surrounding chain that are
  not in the eyespace, including liberties that also touch the opponent.
  Capturing-race OL drops those shared points; L&D OL keeps them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Literal

from exact_math.board import EMPTY, Board, Point, empty_region, neighbors, surrounding_colors
from exact_math.eyes import classify_points, infer_location

Location = Literal["center", "edge", "corner"]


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
        "eyespace = any enclosed empty region, including interior points the chain does not touch",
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
    """Enclosed empty regions bordered only by `color` (and the board edge)."""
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
        if surrounding_colors(board, region) != {color}:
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
