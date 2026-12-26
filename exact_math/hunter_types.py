"""Hunter's six capturing-race types, with the matching comparison.

Richard Hunter, *Counting Liberties and Winning Capturing Races* (via
Sensei's Library *Counting Liberties and Winning Capturing Races* and
the Eye-versus-Eye / Eye-versus-No-Eye / No-Eye-versus-No-Eye pages):

1. No eyes, at most 1 inside liberty
2. No eyes, at least 2 inside liberties
3. One eye vs no eye (me-ari me-nashi)
4. Big eye vs same-size big eye
5. Big eye vs a smaller eye (oonaka-konaka)
6. Small eye vs small eye

This module classifies a fight from liberty counts and dispatches to
that type's comparison. The classic Δ ≥ F formula is not the decision
procedure. Type 2 uses the no-eye seki-threshold counts (equivalent to
liberty-game search on diagrams [5]/[6]/[7]).

Type 2 is a fast heuristic for clean enclosed races: extracted
liberties must partition into exclusive points of one colour versus
shared points, with no mixed corridor. When a connected liberty region
contains both exclusive and shared points, approach-move geometry is
outside the formula's valid domain. Callers with a board should use
`evaluate_hunter_fight_guarded`, which returns "formula not applicable,
use board search" instead of a silent Type 2 verdict.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Iterable, Literal

from exact_math.board import Board, Point, neighbors
from exact_math.libgame import Outcome

SideName = Literal["black", "white"]

TYPE2_NOT_APPLICABLE = "formula not applicable, use board search"


class HunterType(int, Enum):
    NO_EYE_AT_MOST_ONE_INSIDE = 1
    NO_EYE_AT_LEAST_TWO_INSIDE = 2
    ONE_EYE_VS_NO_EYE = 3
    BIG_VS_SAME_SIZE_BIG = 4
    BIG_VS_SMALLER = 5
    SMALL_VS_SMALL = 6


def canonical_eye_liberties(size: int) -> int:
    """Centre big-eye liberty counts: 1,2,3,5,8,12,17 for sizes 1–7.

    Recurrence L(1)=1, L(2)=2, L(n)=L(n-1)+n-2. Does not extend to n=8.
    """
    if size <= 0:
        return 0
    if size == 1:
        return 1
    if size == 2:
        return 2
    if size >= 8:
        raise ValueError("canonical eye liberties stop at size 7")
    return (size * size - 3 * size + 6) // 2


@dataclass(frozen=True)
class SideEyes:
    """One side of a capturing race.

    `eye_size` is the empty-point count of the eyespace (0 = no eye).
    `eye_liberties` is Hunter's EL count. When EL is omitted (0) and
    size is given, EL is filled from the centre table (4→5, 5→8, …).

    Small eye: empty points equal liberties (typically size ≤ 3). A
    4-space in the corner with EL == size is also small. Big eye:
    more liberties than empty points, or a 4+ space that still has
    at least 4 remaining EL after reduction.
    """

    outside: int
    eye_size: int = 0
    eye_liberties: int = 0

    def __post_init__(self) -> None:
        if self.outside < 0 or self.eye_size < 0 or self.eye_liberties < 0:
            raise ValueError("liberty counts must be non-negative")

    @property
    def has_eye(self) -> bool:
        return self.eye_size > 0 or self.eye_liberties > 0

    @property
    def resolved_eye_liberties(self) -> int:
        if not self.has_eye:
            return 0
        if self.eye_liberties:
            return self.eye_liberties
        if self.eye_size:
            return canonical_eye_liberties(self.eye_size)
        return 0

    @property
    def resolved_eye_size(self) -> int:
        if self.eye_size:
            return self.eye_size
        if self.eye_liberties:
            # Size omitted: treat EL as a small eye unless EL exceeds 3
            # (a 3-space has 3 EL; 4 EL already implies a big eye).
            return self.eye_liberties if self.eye_liberties <= 3 else 4
        return 0

    @property
    def small_eye(self) -> bool:
        if not self.has_eye:
            return False
        return not self.big_eye

    @property
    def big_eye(self) -> bool:
        if not self.has_eye:
            return False
        size = self.resolved_eye_size
        el = self.resolved_eye_liberties
        if el > size:
            return True
        # Reduced centre big eye: size ≥ 4 and still ≥ 4 EL remaining.
        # Corner-small 4-space has 3 EL, so it stays small.
        return size >= 4 and el >= 4

    @property
    def exclusive(self) -> int:
        return self.outside + self.resolved_eye_liberties


@dataclass(frozen=True)
class HunterClassification:
    hunter_type: HunterType
    black_count: int
    white_count: int
    formula: str
    outcome: Outcome
    winner: SideName | None
    seki_possible: bool
    notes: tuple[str, ...]
    applicable: bool = True
    validity_reason: str = ""


@dataclass(frozen=True)
class Type2Validity:
    """Whether Type 2 may be applied to extracted liberty geometry."""

    applicable: bool
    reason: str
    mixed_regions: tuple[frozenset[Point], ...] = ()


def classify_hunter_type(black: SideEyes, white: SideEyes, shared: int) -> HunterType:
    if shared < 0:
        raise ValueError("shared liberties must be non-negative")
    b_eye, w_eye = black.has_eye, white.has_eye
    if not b_eye and not w_eye:
        return (
            HunterType.NO_EYE_AT_MOST_ONE_INSIDE
            if shared <= 1
            else HunterType.NO_EYE_AT_LEAST_TWO_INSIDE
        )
    if b_eye != w_eye:
        return HunterType.ONE_EYE_VS_NO_EYE
    if black.small_eye and white.small_eye:
        return HunterType.SMALL_VS_SMALL
    if (
        black.big_eye
        and white.big_eye
        and black.resolved_eye_size == white.resolved_eye_size
    ):
        return HunterType.BIG_VS_SAME_SIZE_BIG
    return HunterType.BIG_VS_SMALLER


def evaluate_hunter_fight(
    black: SideEyes,
    white: SideEyes,
    shared: int,
    *,
    to_move: SideName = "black",
) -> HunterClassification:
    """Assign a Hunter type and run that type's comparison.

    Count-only entry point. It assumes the caller already has a clean
    exclusive-versus-shared partition. Board geometry is checked by
    `evaluate_hunter_fight_guarded`.
    """
    hunter_type = classify_hunter_type(black, white, shared)
    dispatch = {
        HunterType.NO_EYE_AT_MOST_ONE_INSIDE: _type1,
        HunterType.NO_EYE_AT_LEAST_TWO_INSIDE: _type2,
        HunterType.ONE_EYE_VS_NO_EYE: _type3,
        HunterType.BIG_VS_SAME_SIZE_BIG: _type4,
        HunterType.BIG_VS_SMALLER: _type5,
        HunterType.SMALL_VS_SMALL: _type6,
    }
    return dispatch[hunter_type](black, white, shared, to_move)


def check_type2_liberty_partition(
    board: Board,
    black_exclusive: Iterable[Point],
    white_exclusive: Iterable[Point],
    shared_points: Iterable[Point],
) -> Type2Validity:
    """Detect mixed-corridor geometry the Type 2 count cannot see.

    A clean enclosed race keeps exclusive liberties and shared liberties
    in separate connected regions. If one liberty region contains both
    an exclusive point and a shared point, filling those points is an
    approach-move / corridor fight, not a pure liberty count.
    """
    black_ex = frozenset(black_exclusive)
    white_ex = frozenset(white_exclusive)
    shared = frozenset(shared_points)
    exclusive = black_ex | white_ex
    fight = exclusive | shared
    mixed: list[frozenset[Point]] = []
    remaining = set(fight)
    while remaining:
        start = remaining.pop()
        stack = [start]
        region = {start}
        while stack:
            point = stack.pop()
            for nb in neighbors(point[0], point[1], board.size):
                if nb in remaining:
                    remaining.remove(nb)
                    region.add(nb)
                    stack.append(nb)
        frozen = frozenset(region)
        if (frozen & exclusive) and (frozen & shared):
            mixed.append(frozen)
    if mixed:
        return Type2Validity(
            False,
            "extracted liberties mix exclusive and shared points in one "
            "corridor region; Type 2 liberty count is not applicable",
            tuple(mixed),
        )
    return Type2Validity(
        True,
        "exclusive and shared liberties occupy separate regions",
    )


def evaluate_hunter_fight_guarded(
    black: SideEyes,
    white: SideEyes,
    shared: int,
    *,
    board: Board,
    black_exclusive_points: Iterable[Point],
    white_exclusive_points: Iterable[Point],
    shared_points: Iterable[Point],
    to_move: SideName = "black",
) -> HunterClassification:
    """Run Hunter, but refuse Type 2 when the liberty partition is mixed.

    The Type 2 formula is unchanged. Mixed-corridor fights return
    `applicable=False` and formula text asking for board search.
    """
    hunter_type = classify_hunter_type(black, white, shared)
    if hunter_type == HunterType.NO_EYE_AT_LEAST_TWO_INSIDE:
        validity = check_type2_liberty_partition(
            board,
            black_exclusive_points,
            white_exclusive_points,
            shared_points,
        )
        if not validity.applicable:
            return HunterClassification(
                hunter_type,
                black.outside,
                white.outside,
                TYPE2_NOT_APPLICABLE,
                Outcome.UNSETTLED,
                None,
                True,
                (
                    "Hunter type 2: no eyes, at least two inside liberties",
                    TYPE2_NOT_APPLICABLE,
                    validity.reason,
                ),
                applicable=False,
                validity_reason=validity.reason,
            )
    return evaluate_hunter_fight(black, white, shared, to_move=to_move)


def _win(side: SideName) -> tuple[Outcome, SideName]:
    if side == "black":
        return Outcome.BLACK_WIN, "black"
    return Outcome.WHITE_WIN, "white"


def _sente_kills(to_move: SideName) -> tuple[Outcome, None]:
    """Equal counts with seki impossible: who starts decides, so unsettled."""
    del to_move
    return Outcome.UNSETTLED, None


def _type1(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    # No eyes, ≤1 inside: seki is impossible. Compare OL only.
    # OL1 > OL2 ⇒ 2 dies; equal ⇒ sente kills.
    b, w = black.outside, white.outside
    if b > w:
        outcome, winner = _win("black")
    elif w > b:
        outcome, winner = _win("white")
    else:
        outcome, winner = _sente_kills(to_move)
    return HunterClassification(
        HunterType.NO_EYE_AT_MOST_ONE_INSIDE,
        b,
        w,
        "OL vs OL; IL≤1 so seki is impossible; equal → sente kills",
        outcome,
        winner,
        False,
        ("Hunter type 1: no eyes, at most one inside liberty",),
    )


def _type2(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    # No eyes, ≥2 inside. Favourite = more OL. F = IL − 1.
    # Δ < F → seki; Δ = F → sente; Δ > F → favourite kills.
    # Diagrams [5]/[6]/[7]: IL=2, OL 0-0 / 1-0 / 2-0.
    del to_move
    b, w = black.outside, white.outside
    delta = abs(b - w)
    f_value = shared - 1
    if b == w or delta < f_value:
        outcome, winner = Outcome.SEKI, None
    elif delta == f_value:
        outcome, winner = Outcome.UNSETTLED, None
    elif b > w:
        outcome, winner = _win("black")
    else:
        outcome, winner = _win("white")
    return HunterClassification(
        HunterType.NO_EYE_AT_LEAST_TWO_INSIDE,
        b,
        w,
        "no-eye IL≥2: Δ vs F=IL−1 (Δ<F seki, Δ=F sente, Δ>F favourite kills)",
        outcome,
        winner,
        True,
        (
            "Hunter type 2: no eyes, at least two inside liberties",
            "threshold OL1+1 vs OL2+IL; attacker counts one inside liberty",
        ),
    )


def _type3(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    # Me-ari me-nashi: eye side counts OL+EL+IL; no-eye side counts OL.
    # Seki is not possible. Equal → sente kills.
    if black.has_eye and not white.has_eye:
        b = black.exclusive + shared
        w = white.outside
    else:
        b = black.outside
        w = white.exclusive + shared
    if b > w:
        outcome, winner = _win("black")
    elif w > b:
        outcome, winner = _win("white")
    else:
        outcome, winner = _sente_kills(to_move)
    return HunterClassification(
        HunterType.ONE_EYE_VS_NO_EYE,
        b,
        w,
        "eye: OL+EL+IL vs no-eye: OL; seki impossible; equal → sente kills",
        outcome,
        winner,
        False,
        ("Hunter type 3: one eye vs no eye (me-ari me-nashi)",),
    )


def _small_or_same_big(
    black: SideEyes,
    white: SideEyes,
    shared: int,
    to_move: SideName,
    hunter_type: HunterType,
    label: str,
) -> HunterClassification:
    # Group with more OL+EL lives (group 1). Group 2 adds IL:
    # equal → sente; fewer → dies; more → seki.
    # Equal OL+EL: sente if IL=0; seki if IL≥1.
    b_ex, w_ex = black.exclusive, white.exclusive
    if b_ex > w_ex:
        b_count, w_count = b_ex, w_ex + shared
        favourite: SideName | None = "black"
    elif w_ex > b_ex:
        b_count, w_count = b_ex + shared, w_ex
        favourite = "white"
    else:
        b_count, w_count = b_ex, w_ex
        favourite = None

    if favourite is None:
        if shared >= 1:
            outcome, winner = Outcome.SEKI, None
        else:
            outcome, winner = _sente_kills(to_move)
    elif b_count == w_count:
        outcome, winner = Outcome.UNSETTLED, None
    elif favourite == "black" and w_count > b_count:
        outcome, winner = Outcome.SEKI, None
    elif favourite == "white" and b_count > w_count:
        outcome, winner = Outcome.SEKI, None
    elif b_count > w_count:
        outcome, winner = _win("black")
    else:
        outcome, winner = _win("white")

    return HunterClassification(
        hunter_type,
        b_count,
        w_count,
        "more OL+EL lives; other adds IL (equal → sente, fewer → dies, more → seki)",
        outcome,
        winner,
        True,
        (label,),
    )


def _type4(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    return _small_or_same_big(
        black,
        white,
        shared,
        to_move,
        HunterType.BIG_VS_SAME_SIZE_BIG,
        "Hunter type 4: same-size big eyes (small-vs-small comparison)",
    )


def _bigger_eye_is_black(black: SideEyes, white: SideEyes) -> bool:
    """Bigger eyespace wins type 5, not more EL. Size omitted: fall back to big vs small."""
    if black.big_eye and not white.big_eye:
        return True
    if white.big_eye and not black.big_eye:
        return False
    return black.resolved_eye_size > white.resolved_eye_size


def _type5(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    # Bigger eye counts the inside liberties. Seki is not possible.
    # Equal count → sente kills.
    if _bigger_eye_is_black(black, white):
        b = black.exclusive + shared
        w = white.exclusive
    else:
        b = black.exclusive
        w = white.exclusive + shared
    if b > w:
        outcome, winner = _win("black")
    elif w > b:
        outcome, winner = _win("white")
    else:
        outcome, winner = _sente_kills(to_move)
    return HunterClassification(
        HunterType.BIG_VS_SMALLER,
        b,
        w,
        "bigger eye: OL+EL+IL vs smaller: OL+EL; seki impossible; equal → sente kills",
        outcome,
        winner,
        False,
        ("Hunter type 5: big eye vs smaller eye (oonaka-konaka)",),
    )


def _type6(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    return _small_or_same_big(
        black,
        white,
        shared,
        to_move,
        HunterType.SMALL_VS_SMALL,
        "Hunter type 6: small eye vs small eye",
    )
