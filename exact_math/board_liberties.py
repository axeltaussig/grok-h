"""Board-to-liberty-count extractor for capturing races.

Round 1 (`hunter_types.py`, `semeai.py`) takes hand-fed OL / EL / IL.
This module computes those counts from an actual board for two fighting
groups, including the big-eye liberty table and the corner correction
that a squared four is 5 liberties in the centre (and on the side) but
only 3 in the corner.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Literal

from exact_math.board import (
    BLACK,
    EMPTY,
    OPPONENT,
    WHITE,
    Board,
    Point,
    neighbors,
)
from exact_math.eyes import canonical, classify_points, infer_location

Location = Literal["center", "edge", "corner"]

# Centre / side big-eye table: 4=5, 5=8, 6=12, 7=17. n=1..3 are small eyes.
_CENTRE_EYE_LIBS = {1: 1, 2: 2, 3: 3, 4: 5, 5: 8, 6: 12, 7: 17}

# Canonical free-polyomino keys for the corner shapes whose extra
# liberties are void or reduced (Sensei's Library).
_SQUARE_FOUR = canonical([(0, 0), (0, 1), (1, 0), (1, 1)])
_BULKY_FIVE = canonical([(0, 0), (0, 1), (1, 0), (1, 1), (1, 2)])


@dataclass(frozen=True)
class EyeSpace:
    """One exclusive eyespace of a fighting group."""

    empty: frozenset[Point]
    stones_inside: frozenset[Point]
    size: int
    location: Location
    shape: str
    liberties: int
    notes: tuple[str, ...]


@dataclass(frozen=True)
class SideLiberties:
    """OL / EL for one side of a capturing race."""

    color: int
    group: frozenset[Point]
    outside: int
    eye_size: int
    eye_liberties: int
    physical_liberties: int
    outside_points: frozenset[Point]
    eye_points: frozenset[Point]
    eyespaces: tuple[EyeSpace, ...]
    notes: tuple[str, ...]

    @property
    def exclusive(self) -> int:
        return self.outside + self.eye_liberties

    @property
    def has_eye(self) -> bool:
        return self.eye_size > 0 or self.eye_liberties > 0

    @property
    def small_eye(self) -> bool:
        """Small when EL equals the (possibly corner-reduced) eyespace size.

        A centre squared four has EL 5 > size 4, so it is big. A corner
        squared four has EL 3 ≤ size 4, so the extra liberties are void
        and the eye counts as small for Hunter's comparison.
        """
        if not self.has_eye:
            return False
        return self.eye_liberties <= max(self.eye_size, 3) and (
            self.eye_size <= 3 or self.eye_liberties <= self.eye_size
        )

    @property
    def big_eye(self) -> bool:
        return self.has_eye and not self.small_eye


@dataclass(frozen=True)
class RaceLiberties:
    """Computed OL / EL / IL for two fighting groups."""

    black: SideLiberties
    white: SideLiberties
    shared: int
    shared_points: frozenset[Point]
    notes: tuple[str, ...]


def _corner_square_remnant(canon: tuple[Point, ...]) -> bool:
    """True for the three-point corner leftover of a square four."""
    if len(canon) != 3:
        return False
    # Bent three is the leftover after filling one corner-square point.
    return canon == canonical([(0, 0), (0, 1), (1, 0)])


def centre_eye_liberties(size: int) -> int:
    """Big-eye table for a perfect centre (or side) eyespace, no stones inside."""
    if size <= 0:
        return 0
    if size in _CENTRE_EYE_LIBS:
        return _CENTRE_EYE_LIBS[size]
    # n ≥ 8: no killing lump. Capture-metric liberties are not the
    # capturing-race quantity; report the empty-point count.
    return size


def eye_liberties_for_space(
    empty: Iterable[Point],
    *,
    board_size: int,
    stones_inside: int = 0,
    opponent_can_eye: bool = False,
) -> tuple[int, Location, str, tuple[str, ...]]:
    """EL for one eyespace, with corner/side corrections.

    SquaredFour (SL): square four anywhere except the corner has 5
    effective liberties; square four in the corner has 3. Preventing
    the inner corner eye drops that to 2.
    """
    pts = tuple(sorted(set(empty)))
    size = len(pts) + stones_inside
    if size <= 0:
        return 0, "center", "empty", ()
    location = infer_location(pts or [(0, 0)], board_size)
    # Location of the original eyespace includes occupied nakade points
    # only through `pts`; if the eyespace is empty of remaining points,
    # fall back to centre.
    if pts:
        location = infer_location(pts, board_size)
    shape_pts = pts
    name = f"{size}-point eye"
    notes: list[str] = []
    if pts:
        classified = classify_points(pts, location=location)
        name = classified.name

    base = centre_eye_liberties(size)
    el = base
    canon = canonical(pts) if pts else ()

    if location == "edge" and size >= 4:
        notes.append("side/edge eyespace: square four stays 5; corner reduction does not apply")

    if location == "corner" and (
        size >= 4 or (len(pts) == 3 and _corner_square_remnant(canon))
    ):
        el, corner_notes = _corner_eye_liberties(
            size=size,
            canon=canon,
            remaining_empty=len(pts),
            stones_inside=stones_inside,
            opponent_can_eye=opponent_can_eye,
            centre_value=base,
        )
        notes.extend(corner_notes)
    else:
        if stones_inside:
            el = max(0, base - stones_inside)
            notes.append(f"subtract {stones_inside} stone(s) inside from EL {base}")

    return el, location, name, tuple(notes)


def _corner_eye_liberties(
    *,
    size: int,
    canon: tuple[Point, ...],
    remaining_empty: int,
    stones_inside: int,
    opponent_can_eye: bool,
    centre_value: int,
) -> tuple[int, list[str]]:
    notes: list[str] = ["big eyes can be small in the corner"]

    # Squared four in the corner: 3, or 2 after the preventing exchange.
    if size == 4 and (canon == _SQUARE_FOUR or remaining_empty + stones_inside == 4):
        if stones_inside or remaining_empty < 4:
            notes.append("corner squared four after preventing the inner eye: 2 liberties")
            return 2, notes
        notes.append("corner squared four is 3 liberties, not 5")
        return 3, notes

    # Owner already played the preventing stone: three points remain in
    # the corner square, worth 2 liberties rather than a small-eye 3.
    if remaining_empty == 3 and stones_inside == 0 and _corner_square_remnant(canon):
        notes.append("corner square-four remnant after the preventing play: 2 liberties")
        return 2, notes

    # Bulky five in the corner: orientation decides whether it stays big.
    if size == 5 and (canon == _BULKY_FIVE or remaining_empty + stones_inside == 5):
        if opponent_can_eye:
            # SL: after the forced exchange White has 3 (5-2), not 7.
            remaining = 3 if not stones_inside else max(0, 3 - stones_inside)
            notes.append(
                "corner bulky five: opponent can make an inner eye; "
                "counts as 3 after the exchange, not 7"
            )
            return remaining, notes
        # Other orientation stays a big eye: 8, or 7 with one stone inside.
        el = max(0, 8 - stones_inside)
        notes.append("corner bulky five stays big: opponent cannot make an inner eye")
        return el, notes

    # Six-point corner eye: 8-2=6, not 11/12.
    if size == 6:
        el = max(0, 6 - max(0, stones_inside - 1) if stones_inside else 6)
        # Empty six-point: the imagined exchange leaves 6. One stone
        # already inside is that exchange, still 6.
        if stones_inside == 0:
            notes.append("corner six-point eye is 6 liberties (8-2), not 11 or 12")
            return 6, notes
        notes.append("corner six-point eye after the exchange stays 6, minus extra stones")
        return max(0, 6 - max(0, stones_inside - 1)), notes

    # Generic corner reduction: extra big-eye liberties are void when the
    # opponent can make an inner eye; otherwise subtract stones from the
    # centre table.
    if opponent_can_eye and size >= 4:
        el = max(0, remaining_empty)
        notes.append(
            f"corner eyespace size {size}: inner eye voids extra liberties; EL={el}"
        )
        return el, notes

    el = max(0, centre_value - stones_inside)
    if stones_inside:
        notes.append(f"subtract {stones_inside} stone(s) inside from EL {centre_value}")
    return el, notes


def stones_from_spec(board: Board, spec: Point | Iterable[Point], color: int) -> frozenset[Point]:
    """Resolve a seed point or a set of points to the fighting stones."""
    if isinstance(spec, tuple) and len(spec) == 2 and isinstance(spec[0], int):
        seeds = [spec]  # type: ignore[list-item]
    else:
        seeds = list(spec)  # type: ignore[arg-type]
    stones: set[Point] = set()
    for seed in seeds:
        r, c = seed
        if board.get(r, c) != color:
            raise ValueError(f"seed {seed} is not {color}")
        group, _ = board.group_and_liberties(r, c)
        stones.update(group)
    return frozenset(stones)


def liberties_of_stones(board: Board, stones: Iterable[Point]) -> frozenset[Point]:
    libs: set[Point] = set()
    stone_set = set(stones)
    for r, c in stone_set:
        for nr, nc in neighbors(r, c, board.size):
            if board.get(nr, nc) == EMPTY:
                libs.add((nr, nc))
    return frozenset(libs)


def extract_race_liberties(
    board: Board,
    black: Point | Iterable[Point],
    white: Point | Iterable[Point],
) -> RaceLiberties:
    """Compute OL, EL, and IL for two fighting groups on `board`.

    Same-colour chains that share a liberty with the opposing fighting
    stones are merged into that side, so a seki with two white chains
    still reports one White count.
    """
    black_group = stones_from_spec(board, black, BLACK)
    white_group = stones_from_spec(board, white, WHITE)
    black_group, white_group = _merge_fighting_sides(board, black_group, white_group)
    black_libs = liberties_of_stones(board, black_group)
    white_libs = liberties_of_stones(board, white_group)
    shared = black_libs & white_libs

    black_side = _side_liberties(board, BLACK, black_group, white_group, shared, black_libs)
    white_side = _side_liberties(board, WHITE, white_group, black_group, shared, white_libs)
    notes = (
        "OL = exclusive non-eye liberties; EL = eye liberties after big-eye and corner corrections; IL = shared liberties",
        "centre/side squared four EL=5; corner squared four EL=3",
    )
    return RaceLiberties(
        black=black_side,
        white=white_side,
        shared=len(shared),
        shared_points=frozenset(shared),
        notes=notes,
    )


def find_fighting_race(board: Board) -> RaceLiberties | None:
    """Pick the opposite-colour pair that shares the most liberties."""
    best: tuple[int, Point, Point] | None = None
    black_groups = board.groups(BLACK)
    white_groups = board.groups(WHITE)
    for bg, bl in black_groups:
        for wg, wl in white_groups:
            shared = len(bl & wl)
            touching = shared > 0 or _groups_touch(board, bg, wg)
            if not touching:
                continue
            score = shared * 10 + len(bl) + len(wl)
            bseed = next(iter(bg))
            wseed = next(iter(wg))
            if best is None or score > best[0]:
                best = (score, bseed, wseed)
    if best is None:
        return None
    return extract_race_liberties(board, best[1], best[2])


def hunter_counts(race: RaceLiberties) -> tuple[dict, dict, int]:
    """Counts in the shape `hunter_types.SideEyes` expects."""
    def pack(side: SideLiberties) -> dict:
        return {
            "outside": side.outside,
            "eye_size": side.eye_size,
            "eye_liberties": side.eye_liberties,
        }

    return pack(race.black), pack(race.white), race.shared


def _merge_fighting_sides(
    board: Board,
    black: frozenset[Point],
    white: frozenset[Point],
) -> tuple[frozenset[Point], frozenset[Point]]:
    """Add same-colour chains that share a liberty with the other side."""
    changed = True
    black_set, white_set = set(black), set(white)
    while changed:
        changed = False
        black_libs = liberties_of_stones(board, black_set)
        white_libs = liberties_of_stones(board, white_set)
        for group, libs in board.groups(BLACK):
            if group & black_set:
                continue
            if _nakade_prisoner(board, group, WHITE):
                continue
            if libs & white_libs or _groups_touch(board, group, frozenset(white_set)):
                black_set.update(group)
                changed = True
        for group, libs in board.groups(WHITE):
            if group & white_set:
                continue
            if _nakade_prisoner(board, group, BLACK):
                continue
            if libs & black_libs or _groups_touch(board, group, frozenset(black_set)):
                white_set.update(group)
                changed = True
    return frozenset(black_set), frozenset(white_set)


def _nakade_prisoner(board: Board, group: frozenset[Point], enemy: int) -> bool:
    """True when `group` sits inside the enemy and shares no liberty with friends.

    A seki partner chain fails this test: its shared liberties also touch
    the other friendly chain. A nakade stone's liberties touch only itself
    and the surrounding enemy.
    """
    friendly = OPPONENT[enemy]
    saw_enemy = False
    libs = liberties_of_stones(board, group)
    for r, c in group:
        for nr, nc in neighbors(r, c, board.size):
            value = board.get(nr, nc)
            if value == EMPTY or (nr, nc) in group:
                continue
            if value != enemy:
                return False
            saw_enemy = True
    if not saw_enemy:
        return False
    for lr, lc in libs:
        for nr, nc in neighbors(lr, lc, board.size):
            if (nr, nc) not in group and board.get(nr, nc) == friendly:
                return False
    return True


def _groups_touch(board: Board, a: frozenset[Point], b: frozenset[Point]) -> bool:
    bset = set(b)
    for r, c in a:
        for nb in neighbors(r, c, board.size):
            if nb in bset:
                return True
    return False


def _side_liberties(
    board: Board,
    color: int,
    group: frozenset[Point],
    opponent: frozenset[Point],
    shared: frozenset[Point],
    libs: frozenset[Point],
) -> SideLiberties:
    eyespaces = tuple(_eyespaces_of(board, color, group, opponent, shared))
    eye_points: set[Point] = set()
    notes: list[str] = []
    eye_size = 0
    eye_libs = 0
    for space in eyespaces:
        eye_points.update(space.empty)
        eye_size += space.size
        eye_libs += space.liberties
        notes.extend(space.notes)

    outside_points = frozenset(p for p in libs if p not in shared and p not in eye_points)
    # Exclusive liberties that sit in an eyespace are EL, not OL.
    return SideLiberties(
        color=color,
        group=group,
        outside=len(outside_points),
        eye_size=eye_size,
        eye_liberties=eye_libs,
        physical_liberties=len(libs),
        outside_points=outside_points,
        eye_points=frozenset(eye_points),
        eyespaces=eyespaces,
        notes=tuple(notes),
    )


def _eyespaces_of(
    board: Board,
    color: int,
    group: frozenset[Point],
    opponent: frozenset[Point],
    shared: frozenset[Point],
) -> list[EyeSpace]:
    """Exclusive eyespaces: enclosed empty regions, including nakade stones."""
    opponent_color = OPPONENT[color]
    seen_empty: set[Point] = set()
    spaces: list[EyeSpace] = []

    candidates = [
        p
        for p in liberties_of_stones(board, group)
        if p not in shared
    ]
    for start in candidates:
        if start in seen_empty:
            continue
        empty, stones_inside, enclosed = _flood_eyespace(
            board, start, color, group, opponent, opponent_color, shared
        )
        seen_empty.update(empty)
        if not enclosed or not empty:
            continue
        opponent_can_eye = _opponent_can_make_inner_eye(
            board, empty, stones_inside, color, opponent_color
        )
        el, location, name, notes = eye_liberties_for_space(
            empty,
            board_size=board.size,
            stones_inside=len(stones_inside),
            opponent_can_eye=opponent_can_eye,
        )
        size = len(empty) + len(stones_inside)
        spaces.append(
            EyeSpace(
                empty=frozenset(empty),
                stones_inside=frozenset(stones_inside),
                size=size,
                location=location,
                shape=name,
                liberties=el,
                notes=notes,
            )
        )
    return spaces


def _flood_eyespace(
    board: Board,
    start: Point,
    color: int,
    group: frozenset[Point],
    opponent: frozenset[Point],
    opponent_color: int,
    shared: frozenset[Point],
) -> tuple[set[Point], set[Point], bool]:
    """Flood empty points and enclosed opponent stones.

    The region is an eyespace only when every bordering stone is `color`
    (or the board edge) and no point is a shared liberty of the fight.
    """
    empty: set[Point] = set()
    stones_inside: set[Point] = set()
    stack = [start]
    enclosed = True
    group_set = set(group)
    opponent_set = set(opponent)

    while stack:
        r, c = stack.pop()
        if (r, c) in empty or (r, c) in stones_inside:
            continue
        value = board.get(r, c)
        if value == EMPTY:
            if (r, c) in shared:
                enclosed = False
            empty.add((r, c))
            for nr, nc in neighbors(r, c, board.size):
                nv = board.get(nr, nc)
                if nv == EMPTY and (nr, nc) not in empty:
                    stack.append((nr, nc))
                elif nv == opponent_color:
                    stack.append((nr, nc))
                elif nv == color and (nr, nc) not in group_set:
                    # Friendly stone that is not part of the fighting
                    # group still encloses the eye.
                    pass
                elif nv not in (EMPTY, color, opponent_color):
                    enclosed = False
        elif value == opponent_color:
            # Only swallow opponent stones whose liberties stay inside
            # this flood / adjacent to the owner.
            stones_inside.add((r, c))
            for nr, nc in neighbors(r, c, board.size):
                nv = board.get(nr, nc)
                if nv == EMPTY and (nr, nc) not in empty:
                    stack.append((nr, nc))
                elif nv == opponent_color and (nr, nc) not in stones_inside:
                    stack.append((nr, nc))
                elif nv == color:
                    continue
        else:
            continue

    # Enclosure check: every empty point's neighbours are owner colour,
    # swallowed stones, other empty region points, or off-board.
    swallowed = stones_inside
    owner_liberties = liberties_of_stones(board, group)
    for r, c in empty:
        for nr, nc in neighbors(r, c, board.size):
            if (nr, nc) in empty or (nr, nc) in swallowed:
                continue
            if board.get(nr, nc) != color:
                enclosed = False
    # Opponent stones that still have a liberty outside the region are
    # not nakade; the region is then not an exclusive eye.
    for r, c in swallowed:
        for nr, nc in neighbors(r, c, board.size):
            if (nr, nc) in empty or (nr, nc) in swallowed:
                continue
            if board.get(nr, nc) == EMPTY:
                enclosed = False
            elif board.get(nr, nc) == opponent_color:
                enclosed = False

    if any(p in shared for p in empty):
        enclosed = False
    for p in empty:
        if _adjacent_to(board, p, opponent_set) and p not in shared:
            if p in owner_liberties:
                enclosed = False

    # Open board is not an eye. A liberty that floods into dame is OL.
    # Every eyespace point must be a liberty of the owner, except a
    # sealed hole such as the 1-1 point of a corner square four, whose
    # neighbours are all other eyespace points or the board edge.
    if enclosed:
        for p in empty:
            if p in owner_liberties:
                continue
            sealed = True
            for nr, nc in neighbors(p[0], p[1], board.size):
                if (nr, nc) not in empty and (nr, nc) not in swallowed:
                    sealed = False
                    break
                if (nr, nc) in empty and (nr, nc) not in owner_liberties:
                    sealed = False
                    break
            if not sealed:
                enclosed = False
                break

    return empty, stones_inside, enclosed


def _adjacent_to(board: Board, point: Point, stones: set[Point]) -> bool:
    r, c = point
    for nb in neighbors(r, c, board.size):
        if nb in stones:
            return True
    return False


def _opponent_can_make_inner_eye(
    board: Board,
    empty: set[Point],
    stones_inside: set[Point],
    owner: int,
    opponent_color: int,
) -> bool:
    """True when some opponent play inside creates a 1-point eye for them.

    This is the corner mechanism that voids extra big-eye liberties:
    the attacker sits on a point whose remaining neighbours are the
    board edge or other attacker stones / the last empty, so the owner
    cannot capture without the attacker first having an eye.
    """
    region = set(empty) | set(stones_inside)
    if not region:
        return False
    for r, c in empty:
        # Opponent plays here. The stone has an eye if every neighbour
        # is off-board, opponent, or an empty point of this eyespace
        # that is itself a potential eye point (corner 1-2 point).
        eye_ok = True
        empties_touching = 0
        for nr, nc in neighbors(r, c, board.size):
            if (nr, nc) in stones_inside:
                continue
            if (nr, nc) in empty:
                empties_touching += 1
                continue
            if board.get(nr, nc) == opponent_color:
                continue
            eye_ok = False
            break
        if not eye_ok:
            continue
        # A corner point with two edges and two eyespace neighbours can
        # become an eye once the attacker occupies the adjacent corner
        # points. Flag any eyespace point that already sits on two board
        # edges (the 1-1 point) or that is adjacent only to region /
        # opponent / edge.
        on_edge_r = r in (0, board.size - 1)
        on_edge_c = c in (0, board.size - 1)
        if on_edge_r and on_edge_c:
            return True
        if empties_touching <= 1 and (on_edge_r or on_edge_c):
            return True
    # Also: if a 1-1 corner point is in the eyespace, the attacker can
    # aim at making an eye there.
    for r, c in region:
        if r in (0, board.size - 1) and c in (0, board.size - 1):
            return True
    return False
