"""Eye-size and eye-shape classifier.

Geometry in, classification out. Shape names and kill counts follow
Sensei's Library KillableEyeShapes and TableOfEyeshapes. Corner and
edge exceptions are flagged rather than treated as centre shapes.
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
]

_CATALOG = {canon: meta for canon, meta in _CATALOG_RAW}


def classify_points(
    points: Iterable[Point],
    location: Location = "center",
) -> EyeClassification:
    pts = tuple(sorted(set(points)))
    if not pts:
        raise ValueError("eye space is empty")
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

    if location == "corner" and name == "bent four":
        status = "unsettled"
        stones = 1
        notes.append("bent four in the corner is killable; centre bent four is alive")
    if location == "corner" and name == "rectangular six":
        status = "unsettled"
        stones = 1
        notes.append("rectangular six in the corner is not the centre classification")
    if location != "center" and size >= 4:
        notes.append("big eyes can be small on the edge or in the corner")

    if size >= 8:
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
) -> EyeClassification:
    return classify_points(points, location=location)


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
