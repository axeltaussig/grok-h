"""Single entry point for the exact-math pillar.

Takes a board position and a target group and returns one report covering:

- Benson-alive (not implemented in this library; see `BensonStatus`)
- eye-shape classification and kill count
- Hunter type and capturing-race verdict
- seki status

Callers that previously had to wire `eyes.py`, `eyeshape_liberties.py`,
`board_liberties.py`, `hunter_types.py`, and `seki.py` can call
`analyze_group` instead. Internals of those modules are not rewritten.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable, Literal

from exact_math.board import (
    BLACK,
    COLOR_NAME,
    EMPTY,
    OPPONENT,
    Board,
    Point,
    neighbors,
)
from exact_math.board_liberties import extract_race_liberties, hunter_counts
from exact_math.eyes import EyeClassification, classify_points
from exact_math.eyeshape_liberties import extract_eyeshape_liberties
from exact_math.hunter_types import (
    HunterClassification,
    HunterType,
    SideEyes,
    evaluate_hunter_fight_guarded,
)
from exact_math.libgame import Outcome
from exact_math.seki import SekiReport, detect_seki
from exact_math.topology import topological_life

ToMove = Literal["black", "white"]

# Board seki search is local and memoized, but open dame still branch.
# Existing seki fixtures stay well under this empty-point count.
SEKI_EMPTY_LIMIT = 16

BENSON_UNAVAILABLE = (
    "Benson's algorithm is not implemented in eyes.py or any other "
    "exact_math module. Landman topological life is reported separately "
    "and is not Benson-alive."
)


@dataclass(frozen=True)
class BensonStatus:
    """Benson unconditional life.

    `available` is False until a Benson implementation exists. `alive` is
    then None. Do not treat `alive is None` as dead.
    """

    available: bool
    alive: bool | None
    reason: str


@dataclass(frozen=True)
class TopologicalLifeStatus:
    """Landman topological life for the target colour. Not Benson-alive."""

    alive: bool
    reason: str


@dataclass(frozen=True)
class EyeShapeReport:
    """One enclosed eyespace of the target group."""

    points: tuple[Point, ...]
    size: int
    name: str
    status: str
    stones_to_kill: int | None
    kill_count: int | None
    location: str
    outside_liberties: int
    vital_points: tuple[Point, ...]
    local_result: str | None
    notes: tuple[str, ...]


@dataclass(frozen=True)
class HunterRaceReport:
    """Hunter type and capturing-race verdict for the target vs opponent."""

    hunter_type: int
    hunter_type_name: str
    outcome: str
    winner: str | None
    formula: str
    applicable: bool
    validity_reason: str
    seki_possible: bool
    black_count: int
    white_count: int
    shared: int
    black_outside: int
    white_outside: int
    black_eye_size: int
    white_eye_size: int
    black_eye_liberties: int
    white_eye_liberties: int
    notes: tuple[str, ...]


@dataclass(frozen=True)
class SekiStatus:
    """Board-search seki verdict for the target fight."""

    is_seki: bool
    unsettled: bool
    outcome: str
    reason: str
    cycle_detected: bool
    fixed_point: bool


@dataclass(frozen=True)
class GroupReport:
    """One return shape for a board position and a target group."""

    color: int
    color_name: str
    group: tuple[Point, ...]
    opponent: tuple[Point, ...] | None
    benson: BensonStatus
    topological_life: TopologicalLifeStatus
    eyes: tuple[EyeShapeReport, ...]
    kill_count: int | None
    hunter: HunterRaceReport | None
    seki: SekiStatus
    notes: tuple[str, ...]

    def as_dict(self) -> dict:
        return asdict(self)


def analyze_group(
    board: Board | str,
    target: Point | Iterable[Point],
    *,
    opponent: Point | Iterable[Point] | None = None,
    to_move: ToMove = "black",
    seki_max_depth: int = 16,
) -> GroupReport:
    """Analyse one group on a board and return the combined report.

    `board` is a `Board` or an ASCII diagram (`X` black, `O` white, `.` empty).
    `target` is a seed point `(r, c)` or a collection of points of one colour.
    `opponent` is optional; if omitted, the opposite-colour group that shares
    the most liberties with the target (or touches it) is used.
    """
    position = _as_board(board)
    color, group = _resolve_group(position, target)
    notes: list[str] = []

    benson = BensonStatus(False, None, BENSON_UNAVAILABLE)
    landman = topological_life(position, color)
    topo = TopologicalLifeStatus(landman.alive, landman.reason)

    extracted = extract_eyeshape_liberties(position, group)
    eyes = tuple(
        _classify_eyespace(space.empty, space.location, extracted.outside)
        for space in extracted.eyespaces
    )
    kill_count = _group_kill_count(eyes)
    if not eyes:
        notes.append("target group has no enclosed eyespace")

    opponent_group: frozenset[Point] | None = None
    hunter: HunterRaceReport | None = None
    if opponent is not None:
        opp_color, opponent_group = _resolve_group(position, opponent)
        if opp_color != OPPONENT[color]:
            raise ValueError("opponent must be the opposite colour of the target")
    else:
        opponent_group = _find_opponent(position, group, color)
        if opponent_group is None:
            notes.append("no opposing group found; Hunter race and seki fight skipped")

    if opponent_group is not None:
        hunter = _hunter_report(position, color, group, opponent_group, to_move)
        seki = _seki_status(
            position, color, group, opponent_group, to_move, seki_max_depth
        )
        if seki.reason.startswith("board has"):
            notes.append(seki.reason)
    else:
        seki = SekiStatus(
            False,
            False,
            Outcome.SEKI.value,
            "need one essential group of each colour",
            False,
            False,
        )

    notes.append(BENSON_UNAVAILABLE)
    notes.append(
        "board seki search treats a group as alive while its seed stones "
        "remain; eye-shape life is reported separately"
    )
    return GroupReport(
        color=color,
        color_name=COLOR_NAME[color],
        group=tuple(sorted(group)),
        opponent=tuple(sorted(opponent_group)) if opponent_group is not None else None,
        benson=benson,
        topological_life=topo,
        eyes=eyes,
        kill_count=kill_count,
        hunter=hunter,
        seki=seki,
        notes=tuple(notes),
    )


def analyze_position(
    board: Board | str,
    target: Point | Iterable[Point],
    **kwargs,
) -> GroupReport:
    """Alias for `analyze_group`."""
    return analyze_group(board, target, **kwargs)


def _as_board(board: Board | str) -> Board:
    if isinstance(board, Board):
        return board
    if isinstance(board, str):
        return Board.from_ascii(board)
    raise TypeError("board must be a Board or an ASCII diagram string")


def _is_point(spec: object) -> bool:
    return (
        isinstance(spec, tuple)
        and len(spec) == 2
        and isinstance(spec[0], int)
        and isinstance(spec[1], int)
    )


def _resolve_group(
    board: Board, spec: Point | Iterable[Point]
) -> tuple[int, frozenset[Point]]:
    seeds = [spec] if _is_point(spec) else list(spec)  # type: ignore[arg-type]
    if not seeds:
        raise ValueError("target group is empty")
    stones: set[Point] = set()
    color: int | None = None
    for seed in seeds:
        r, c = seed
        if not (0 <= r < board.size and 0 <= c < board.size):
            raise ValueError(f"seed {seed} is off the board")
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


def _liberties(board: Board, stones: Iterable[Point]) -> frozenset[Point]:
    libs: set[Point] = set()
    for r, c in stones:
        for nr, nc in neighbors(r, c, board.size):
            if board.get(nr, nc) == EMPTY:
                libs.add((nr, nc))
    return frozenset(libs)


def _groups_touch(board: Board, left: frozenset[Point], right: frozenset[Point]) -> bool:
    for r, c in left:
        for nb in neighbors(r, c, board.size):
            if nb in right:
                return True
    return False


def _find_opponent(
    board: Board, group: frozenset[Point], color: int
) -> frozenset[Point] | None:
    opp = OPPONENT[color]
    group_libs = _liberties(board, group)
    best: tuple[int, frozenset[Point]] | None = None
    for other, other_libs in board.groups(opp):
        shared = len(group_libs & other_libs)
        touching = shared > 0 or _groups_touch(board, group, other)
        if not touching:
            continue
        score = shared * 10 + len(other_libs) + len(other)
        if best is None or score > best[0]:
            best = (score, other)
    return None if best is None else best[1]


def _classify_eyespace(
    points: Iterable[Point],
    location: str,
    outside_liberties: int,
) -> EyeShapeReport:
    classified: EyeClassification = classify_points(
        points,
        location=location,  # type: ignore[arg-type]
        outside_liberties=outside_liberties,
    )
    pts = tuple(sorted(set(points)))
    return EyeShapeReport(
        points=pts,
        size=classified.size,
        name=classified.name,
        status=classified.status,
        stones_to_kill=classified.stones_to_kill,
        kill_count=classified.stones_to_kill,
        location=classified.location,
        outside_liberties=outside_liberties,
        vital_points=classified.vital_points,
        local_result=classified.local_result,
        notes=classified.notes,
    )


def _group_kill_count(eyes: tuple[EyeShapeReport, ...]) -> int | None:
    """Kill count of a single eyespace; None when there is no unique count.

    Two or more eyespaces do not collapse to one kill count: each eye is
    reported separately. An alive eyespace has `stones_to_kill is None`.
    """
    if len(eyes) != 1:
        return None
    return eyes[0].kill_count


def _seeds_by_color(
    color: int,
    group: frozenset[Point],
    opponent: frozenset[Point],
) -> tuple[Point, Point]:
    target_seed = next(iter(group))
    opponent_seed = next(iter(opponent))
    if color == BLACK:
        return target_seed, opponent_seed
    return opponent_seed, target_seed


def _hunter_report(
    board: Board,
    color: int,
    group: frozenset[Point],
    opponent: frozenset[Point],
    to_move: ToMove,
) -> HunterRaceReport:
    black_seed, white_seed = _seeds_by_color(color, group, opponent)
    race = extract_race_liberties(board, black_seed, white_seed)
    black_counts, white_counts, shared = hunter_counts(race)
    black = SideEyes(**black_counts)
    white = SideEyes(**white_counts)
    classified: HunterClassification = evaluate_hunter_fight_guarded(
        black,
        white,
        shared,
        board=board,
        black_exclusive_points=race.black.outside_points | race.black.eye_points,
        white_exclusive_points=race.white.outside_points | race.white.eye_points,
        shared_points=race.shared_points,
        to_move=to_move,
    )
    hunter_type = classified.hunter_type
    type_name = (
        hunter_type.name.lower()
        if isinstance(hunter_type, HunterType)
        else str(hunter_type)
    )
    return HunterRaceReport(
        hunter_type=int(hunter_type),
        hunter_type_name=type_name,
        outcome=classified.outcome.value,
        winner=classified.winner,
        formula=classified.formula,
        applicable=classified.applicable,
        validity_reason=classified.validity_reason,
        seki_possible=classified.seki_possible,
        black_count=classified.black_count,
        white_count=classified.white_count,
        shared=shared,
        black_outside=race.black.outside,
        white_outside=race.white.outside,
        black_eye_size=race.black.eye_size,
        white_eye_size=race.white.eye_size,
        black_eye_liberties=race.black.eye_liberties,
        white_eye_liberties=race.white.eye_liberties,
        notes=classified.notes,
    )


def _seki_status(
    board: Board,
    color: int,
    group: frozenset[Point],
    opponent: frozenset[Point],
    to_move: ToMove,
    max_depth: int,
) -> SekiStatus:
    empties = sum(board.get(*point) == EMPTY for point in board.points())
    if empties > SEKI_EMPTY_LIMIT:
        return SekiStatus(
            False,
            True,
            Outcome.UNSETTLED.value,
            (
                f"board has {empties} empty points; local seki search is "
                f"limited to {SEKI_EMPTY_LIMIT} empties, crop the fight"
            ),
            False,
            False,
        )
    black_seed, white_seed = _seeds_by_color(color, group, opponent)
    report: SekiReport = detect_seki(
        board,
        black_group=black_seed,
        white_group=white_seed,
        to_move=to_move,
        max_depth=max_depth,
    )
    return SekiStatus(
        is_seki=report.is_seki,
        unsettled=report.unsettled,
        outcome=report.outcome.value,
        reason=report.reason,
        cycle_detected=report.cycle_detected,
        fixed_point=report.fixed_point,
    )
