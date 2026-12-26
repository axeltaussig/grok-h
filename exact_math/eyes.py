"""Eye-size and eye-shape classifier.

Geometry in, classification out. Shape names and kill counts follow
Sensei's Library KillableEyeShapes and TableOfEyeshapes. Corner
exceptions (rectangular six / eight, square nine, bent four, twisted
four, and the "big eyes can be small in the corner" liberty correction)
override the centre table. Side rectangular six keeps the centre status.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Literal

Point = tuple[int, int]
Location = Literal["center", "edge", "corner"]
Status = Literal["dead", "unsettled", "alive"]


@dataclass(frozen=True)
class EyeClassification:
    size: int
    name: str
    status: Status
    stones_to_kill: int | None
    effective_liberties: int | None
    vital_points: tuple[Point, ...]
    location: Location
    notes: tuple[str, ...] = ()
    outside_liberties: int | None = None
    local_result: str | None = None

    @property
    def killable(self) -> bool:
        return self.status in {"dead", "unsettled"}


def _normalize(points: Iterable[Point]) -> tuple[Point, ...]:
    pts = list(points)
    if not pts:
        return ()
    min_r = min(r for r, _ in pts)
    min_c = min(c for _, c in pts)
    return tuple(sorted((r - min_r, c - min_c) for r, c in pts))


def _transforms(points: tuple[Point, ...]) -> list[tuple[Point, ...]]:
    variants: list[tuple[Point, ...]] = []
    current = points
    for _ in range(4):
        variants.append(_normalize(current))
        variants.append(_normalize((r, -c) for r, c in current))
        current = tuple((c, -r) for r, c in current)
    unique = []
    seen = set()
    for item in variants:
        if item not in seen:
            seen.add(item)
            unique.append(item)
    return unique


def canonical(points: Iterable[Point]) -> tuple[Point, ...]:
    normalized = _normalize(points)
    return min(_transforms(normalized))


def _shape(
    coords: Iterable[Point],
    name: str,
    status: Status,
    stones_to_kill: int | None,
    liberties: int | None,
    vital: Iterable[Point] = (),
) -> tuple[tuple[Point, ...], dict]:
    canon = canonical(coords)
    vital_canon = tuple(sorted(canonical_vital(coords, vital)))
    return canon, {
        "name": name,
        "status": status,
        "stones_to_kill": stones_to_kill,
        "effective_liberties": liberties,
        "vital": vital_canon,
        "raw": _normalize(coords),
        "raw_vital": tuple(_normalize(vital)) if vital else (),
    }


def canonical_vital(shape: Iterable[Point], vital: Iterable[Point]) -> tuple[Point, ...]:
    """Map vital points into the canonical orientation of `shape`."""
    shape_n = _normalize(shape)
    vital_n = set(_normalize_together(shape, vital))
    target = canonical(shape)
    for transformed, mapping in _transform_maps(shape_n):
        if transformed == target:
            return tuple(sorted(mapping[p] for p in vital_n if p in mapping))
    return tuple(sorted(vital_n))


def _normalize_together(shape: Iterable[Point], vital: Iterable[Point]) -> tuple[Point, ...]:
    pts = list(shape)
    min_r = min(r for r, _ in pts)
    min_c = min(c for _, c in pts)
    return tuple((r - min_r, c - min_c) for r, c in vital)


def _transform_maps(points: tuple[Point, ...]) -> list[tuple[tuple[Point, ...], dict[Point, Point]]]:
    maps = []
    current = list(points)
    for _ in range(4):
        for reflect in (False, True):
            src = [(r, -c) if reflect else (r, c) for r, c in current]
            min_r = min(r for r, _ in src)
            min_c = min(c for _, c in src)
            mapping = {}
            dest = []
            for (or_, oc), (nr, nc) in zip(current, src):
                mapped = (nr - min_r, nc - min_c)
                mapping[(or_, oc)] = mapped
                dest.append(mapped)
            maps.append((tuple(sorted(dest)), mapping))
        current = [(c, -r) for r, c in current]
    return maps


# Centre shapes from Sensei's Library. Coordinates are one embedding;
# matching uses the canonical free-polyomino form.
_CATALOG_RAW = [
    _shape([(0, 0)], "one-point eye", "dead", 0, 1, [(0, 0)]),
    _shape([(0, 0), (0, 1)], "two-point eye", "dead", 0, 2),
    _shape([(0, 0), (0, 1), (0, 2)], "straight three", "unsettled", 1, 3, [(0, 1)]),
    _shape([(0, 0), (0, 1), (1, 0)], "bent three", "unsettled", 1, 3, [(0, 0)]),
    _shape([(0, 0), (0, 1), (1, 0), (1, 1)], "square four", "dead", 0, 5),
    _shape([(0, 0), (0, 1), (0, 2), (1, 1)], "pyramid four", "unsettled", 1, 5, [(0, 1)]),
    _shape([(0, 0), (0, 1), (0, 2), (0, 3)], "straight four", "alive", 2, 5),
    _shape([(0, 0), (0, 1), (1, 1), (1, 2)], "twisted four", "alive", 2, 5),
    _shape([(0, 0), (1, 0), (2, 0), (2, 1)], "bent four", "alive", 2, 5),
    _shape([(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)], "crossed five", "unsettled", 1, 8, [(1, 1)]),
    _shape([(0, 0), (0, 1), (1, 0), (1, 1), (1, 2)], "bulky five", "unsettled", 1, 8, [(1, 1)]),
    _shape([(0, 0), (0, 1), (0, 2), (1, 1), (2, 1)], "T-five", "alive", 2, 8),
    _shape([(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)], "Z-five", "alive", 2, 8),
    _shape([(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)], "V-five", "alive", 2, 8),
    _shape([(0, 0), (0, 1), (0, 2), (0, 3), (1, 1)], "stick-plus-five", "alive", 2, 8),
    _shape(
        [(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 1)],
        "rabbity six",
        "unsettled",
        1,
        12,
        [(1, 1)],
    ),
    _shape(
        [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)],
        "rectangular six",
        "alive",
        2,
        12,
    ),
    _shape(
        [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (3, 1)],
        "butterfly seven",
        "alive",
        3,
        17,
    ),
    _shape(
        [(r, c) for r in range(2) for c in range(4)],
        "rectangular eight",
        "alive",
        None,
        None,
    ),
    _shape(
        [(r, c) for r in range(3) for c in range(3)],
        "square nine",
        "alive",
        None,
        None,
    ),
]

_CATALOG = {canon: meta for canon, meta in _CATALOG_RAW}


def classify_points(
    points: Iterable[Point],
    location: Location = "center",
    outside_liberties: int | None = None,
) -> EyeClassification:
    pts = tuple(sorted(set(points)))
    if not pts:
        raise ValueError("eye space is empty")
    if outside_liberties is not None and outside_liberties < 0:
        raise ValueError("outside liberties must be non-negative")
    size = len(pts)
    canon = canonical(pts)
    notes: list[str] = []
    meta = _CATALOG.get(canon)

    if meta is None:
        status, stones, liberties, name = _fallback(size)
        vital: tuple[Point, ...] = ()
        notes.append("shape is not in the named killable-eye catalog")
    else:
        status = meta["status"]
        stones = meta["stones_to_kill"]
        liberties = meta["effective_liberties"]
        name = meta["name"]
        vital = _vital_in_original(pts, meta)

    local_result: str | None = None
    corner_exception = False

    if location == "edge" and name == "rectangular six":
        notes.append(
            "rectangular six on the side keeps the centre status: alive, "
            "vital points miai"
        )

    if location == "corner":
        (
            status,
            stones,
            liberties,
            vital,
            local_result,
            corner_exception,
            corner_notes,
        ) = _apply_corner_rules(
            pts,
            name=name,
            size=size,
            status=status,
            stones=stones,
            liberties=liberties,
            vital=vital,
            outside_liberties=outside_liberties,
        )
        notes.extend(corner_notes)

    if location != "center" and size >= 4:
        notes.append("big eyes can be small on the edge or in the corner")

    if size >= 8 and not corner_exception:
        status = "alive"
        stones = None
        liberties = None
        notes.append("from 8 points there is no killing lump; the inside stones must live")

    return EyeClassification(
        size=size,
        name=name,
        status=status,
        stones_to_kill=stones,
        effective_liberties=liberties,
        vital_points=vital,
        location=location,
        notes=tuple(notes),
        outside_liberties=outside_liberties,
        local_result=local_result,
    )


def _fallback(size: int) -> tuple[Status, int | None, int | None, str]:
    liberties = _bulk_liberties(size)
    if size <= 2:
        return "dead", 0, liberties, f"{size}-point eye"
    if size == 3:
        return "unsettled", 1, 3, "three-point eye"
    return "alive", None, liberties, f"{size}-point eye"


def _bulk_liberties(size: int) -> int | None:
    # Recurrence from BigEyeLiberties: f(3)=3, f(n)=n-2+f(n-1) for n>=4.
    # Equivalent closed form (n^2 - 3n + 6)/2 for n>=3, and 1,2 for n=1,2.
    if size <= 0:
        return None
    if size == 1:
        return 1
    if size == 2:
        return 2
    return (size * size - 3 * size + 6) // 2


def _vital_in_original(points: tuple[Point, ...], meta: dict) -> tuple[Point, ...]:
    shape_n = _normalize(points)
    target = canonical(points)
    vital_canon = set(meta["vital"])
    if not vital_canon:
        return ()
    # Find a transform from normalized original to canonical, invert it.
    min_r = min(r for r, _ in points)
    min_c = min(c for _, c in points)
    for transformed, mapping in _transform_maps(shape_n):
        if transformed != target:
            continue
        inverse = {dst: src for src, dst in mapping.items()}
        original = []
        for vital in vital_canon:
            if vital not in inverse:
                continue
            nr, nc = inverse[vital]
            original.append((nr + min_r, nc + min_c))
        return tuple(sorted(original))
    return ()


def classify_eye_shape(
    points: Iterable[Point],
    location: Location = "center",
    outside_liberties: int | None = None,
) -> EyeClassification:
    return classify_points(
        points, location=location, outside_liberties=outside_liberties
    )


def _corner_anchor(points: tuple[Point, ...]) -> Point:
    """Guess the 1-1 point of a corner eyespace.

    Prefer a point that sits on both minimum row and minimum column
    (top-left embedding). Otherwise use the occupied bounding-box corner
    nearest the origin of the normalized shape.
    """
    rows = [r for r, _ in points]
    cols = [c for _, c in points]
    min_r, min_c = min(rows), min(cols)
    max_r, max_c = max(rows), max(cols)
    occupied = set(points)
    candidates = [
        (min_r, min_c),
        (min_r, max_c),
        (max_r, min_c),
        (max_r, max_c),
    ]
    for cand in candidates:
        if cand in occupied:
            return cand
    return (min_r, min_c)


def _points_on_corner_arms(
    points: tuple[Point, ...], anchor: Point
) -> tuple[int, int]:
    ar, ac = anchor
    on_row = sum(1 for r, _ in points if r == ar)
    on_col = sum(1 for _, c in points if c == ac)
    return on_row, on_col


def _two_two_point(points: tuple[Point, ...], anchor: Point) -> Point | None:
    ar, ac = anchor
    occupied = set(points)
    rows = {r for r, _ in points}
    cols = {c for _, c in points}
    dr = 1 if any(r > ar for r in rows) else -1
    dc = 1 if any(c > ac for c in cols) else -1
    candidate = (ar + dr, ac + dc)
    if candidate in occupied:
        return candidate
    return None


def _apply_corner_rules(
    points: tuple[Point, ...],
    *,
    name: str,
    size: int,
    status: Status,
    stones: int | None,
    liberties: int | None,
    vital: tuple[Point, ...],
    outside_liberties: int | None,
) -> tuple[
    Status,
    int | None,
    int | None,
    tuple[Point, ...],
    str | None,
    bool,
    list[str],
]:
    notes: list[str] = []
    local_result: str | None = None
    exception = False
    anchor = _corner_anchor(points)
    two_two = _two_two_point(points, anchor)

    if name == "square four":
        liberties = 3
        notes.append(
            "squared four in the corner has 3 liberties, not 5; "
            "preventing the inner eye leaves 2"
        )
        local_result = "dead; 3 liberties (2 after preventing the inner eye)"

    if name == "bulky five":
        on_row, on_col = _points_on_corner_arms(points, anchor)
        stay_big = max(on_row, on_col) >= 3
        if stay_big:
            liberties = 7
            notes.append(
                "bulky five in this corner orientation stays a big eye: "
                "7 liberties vs 5, big-eye side wins"
            )
            local_result = "big eye; 7 vs 5"
        else:
            liberties = 3
            notes.append(
                "bulky five in this corner orientation needs a 2-move "
                "exchange first: 5-2=3 liberties, dead even with sente"
            )
            local_result = "small after exchange; 3 vs 5"

    if size == 6:
        liberties = 6
        notes.append(
            "six-point big eye in the corner: count 8-2=6, not 11; "
            "sente wins an equal race"
        )
        if local_result is None:
            local_result = "6 liberties, not 11"

    if name in {"bent four", "twisted four"}:
        exception = True
        if outside_liberties is not None and outside_liberties >= 2:
            status = "alive"
            stones = 2
            if name == "bent four":
                notes.append(
                    "bent four in the corner with ≥2 outside liberties is alive: "
                    "oshitsubushi works"
                )
            else:
                notes.append(
                    "twisted four in the corner with ≥2 outside liberties is "
                    "alive with three points: oshitsubushi works"
                )
            local_result = "alive"
        else:
            status = "unsettled"
            stones = 1
            notes.append(
                f"{name} in the corner is killable; centre {name} is alive"
            )
            if outside_liberties is None or outside_liberties < 2:
                notes.append(
                    "fewer than two outside liberties: attacker can start a ko"
                )
            local_result = "ko" if outside_liberties in {0, 1} else "unsettled"
        if two_two is not None:
            vital = (two_two,)

    if name == "rectangular six":
        exception = True
        if two_two is not None:
            vital = (two_two,)
        if outside_liberties is None:
            status = "unsettled"
            stones = 1
            notes.append(
                "rectangular six in the corner depends on outside liberties: "
                "0 dead / 1 ko / ≥2 alive; centre status is alive"
            )
            local_result = "depends on outside liberties"
        elif outside_liberties == 0:
            status = "dead"
            stones = 0
            notes.append(
                "rectangular six in the corner, 0 outside liberties: "
                "attacker kills unconditionally at the vital point; "
                "defender lives with 5 points at a or b"
            )
            local_result = "dead if attacker first"
        elif outside_liberties == 1:
            status = "unsettled"
            stones = 1
            notes.append(
                "rectangular six in the corner, 1 outside liberty: ko "
                "(rogue ko). Defender throw-in is required, else bent four "
                "in the corner. Attacker must win the ko twice to kill; "
                "defender once to live. Killing placement fails: defender "
                "is not in atari"
            )
            local_result = "ko"
        else:
            status = "alive"
            stones = 2
            notes.append(
                "rectangular six in the corner, ≥2 outside liberties: "
                "unconditionally alive; oshitsubushi works because ≥2 "
                "liberties remain"
            )
            local_result = "alive"

    if name == "rectangular eight":
        exception = True
        if outside_liberties is None or outside_liberties == 0:
            status = "unsettled"
            stones = None
            liberties = None
            notes.append(
                "rectangular eight in the corner, 0 outside liberties: "
                "hyperactive. Komaster attacker can often make sente seki; "
                "variation is 10,000-year ko, usually worse than seki"
            )
            local_result = "hyperactive; sente seki or 10,000-year ko"
        else:
            status = "alive"
            stones = None
            liberties = None
            notes.append(
                "rectangular eight in the corner, ≥1 outside liberty: "
                "alive with 7 points (throw-in + oiotoshi; without the "
                "liberty the throw-in is self-atari)"
            )
            local_result = "alive with 7 points"

    if name == "square nine":
        exception = True
        if two_two is not None:
            vital = (two_two,)
        if outside_liberties is None or outside_liberties == 0:
            status = "unsettled"
            stones = 1
            liberties = None
            notes.append(
                "square nine in the corner, 0 outside liberties: attacker "
                "can force sente seki at the vital point; 2 and 4 are miai. "
                "A defender move exists that avoids the 10,000-year ko. "
                "If the defender tenukis after the attack, the eyespace is "
                "almost-filled with bulky five and the group is dead"
            )
            local_result = "sente seki; tenuki dies to bulky five"
        elif outside_liberties == 1:
            status = "unsettled"
            stones = 1
            liberties = None
            notes.append(
                "square nine in the corner, 1 outside liberty: same main "
                "line as 0 OL, except the attacker must play in gote to "
                "make seki"
            )
            local_result = "gote seki"
        else:
            status = "alive"
            stones = None
            liberties = None
            notes.append(
                "square nine in the corner, ≥2 outside liberties: the seki "
                "attempt fails. Hyperactive if the attacker is komaster; "
                "otherwise gote seki remains available to the attacker only "
                "as a concession"
            )
            local_result = "alive; seki attempt fails"

    if size >= 4 and name not in {
        "square four",
        "bulky five",
        "rectangular six",
        "rectangular eight",
        "square nine",
        "bent four",
        "twisted four",
    }:
        notes.append(
            "corner geometry can void extra eye liberties; do not use the "
            "centre big-eye table unchanged"
        )

    return status, stones, liberties, vital, local_result, exception, notes


def infer_location(points: Iterable[Point], board_size: int) -> Location:
    pts = list(points)
    on_edge = any(r in (0, board_size - 1) or c in (0, board_size - 1) for r, c in pts)
    rows = {r for r, _ in pts}
    cols = {c for _, c in pts}
    corner = (
        (0 in rows or board_size - 1 in rows)
        and (0 in cols or board_size - 1 in cols)
        and on_edge
    )
    if corner:
        return "corner"
    if on_edge:
        return "edge"
    return "center"
