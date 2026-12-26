"""Hunter's six capturing-race types, with the matching comparison.

Richard Hunter, *Counting Liberties and Winning Capturing Races* (via
Sensei's Library): capturing races partition into six types, each with
its own liberty comparison. This module classifies a fight and dispatches
to that type's formula. The classic Δ ≥ F formula is *not* used as the
decision procedure; each type has an explicit count comparison, and
eyeless fights with enough shared liberties fall through to liberty-game
search for the seki threshold.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Literal

from exact_math.libgame import Outcome
from exact_math.semeai import evaluate_liberty_race

SideName = Literal["black", "white"]


class HunterType(int, Enum):
    NO_EYE_AT_MOST_ONE_INSIDE = 1
    NO_EYE_AT_LEAST_TWO_INSIDE = 2
    ONE_EYE_VS_NO_EYE = 3
    BIG_VS_SAME_SIZE_BIG = 4
    BIG_VS_SMALLER = 5
    SMALL_VS_SMALL = 6


@dataclass(frozen=True)
class SideEyes:
    """One side of a capturing race.

    `eye_size` is the empty-point count of the eyespace (0 = no eye).
    `eye_liberties` is Hunter's EL count. A *small* eye has size == EL
    (typically size ≤ 3). A *big* eye has EL > size (4→5, 5→8, …).
    """

    outside: int
    eye_size: int = 0
    eye_liberties: int = 0

    @property
    def has_eye(self) -> bool:
        return self.eye_size > 0 or self.eye_liberties > 0

    @property
    def small_eye(self) -> bool:
        if not self.has_eye:
            return False
        size = self.eye_size or self.eye_liberties
        el = self.eye_liberties or self.eye_size
        return el <= size and size <= 3

    @property
    def big_eye(self) -> bool:
        return self.has_eye and not self.small_eye

    @property
    def exclusive(self) -> int:
        el = self.eye_liberties if self.has_eye else 0
        return self.outside + el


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


def classify_hunter_type(black: SideEyes, white: SideEyes, shared: int) -> HunterType:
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
    if black.big_eye and white.big_eye and black.eye_size == white.eye_size:
        return HunterType.BIG_VS_SAME_SIZE_BIG
    return HunterType.BIG_VS_SMALLER


def evaluate_hunter_fight(
    black: SideEyes,
    white: SideEyes,
    shared: int,
    *,
    to_move: SideName = "black",
) -> HunterClassification:
    """Assign a Hunter type and run that type's comparison."""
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


def _compare_counts(
    black_count: int,
    white_count: int,
    *,
    seki_if_second_ahead: bool,
    to_move: SideName,
    favourite: SideName | None,
) -> tuple[Outcome, SideName | None]:
    """Equal counts: sente kills. Strictly larger count lives / kills."""
    if black_count == white_count:
        if favourite is not None:
            # Favourite (more OL+EL before adding IL) already lives; the
            # other side's added IL tied the count → sente lives/dies.
            return Outcome.UNSETTLED, None
        winner: SideName = to_move
        return (
            Outcome.BLACK_WIN if winner == "black" else Outcome.WHITE_WIN
        ), winner
    if black_count > white_count:
        return Outcome.BLACK_WIN, "black"
    if seki_if_second_ahead and favourite == "black":
        return Outcome.SEKI, None
    if seki_if_second_ahead and favourite == "white":
        return Outcome.SEKI, None
    return Outcome.WHITE_WIN, "white"


def _type1(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    # No eyes, ≤1 inside: seki is impossible. Equal OL → sente kills.
    b, w = black.outside, white.outside
    outcome, winner = _compare_counts(b, w, seki_if_second_ahead=False, to_move=to_move, favourite=None)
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
    # No eyes, ≥2 inside: seki threshold. Use the liberty-game search so
    # diagrams [5]/[6]/[7] stay consistent with the rest of exact_math.
    race = evaluate_liberty_race(
        black.outside,
        white.outside,
        shared,
        to_move=to_move,
    )
    return HunterClassification(
        HunterType.NO_EYE_AT_LEAST_TWO_INSIDE,
        black.outside,
        white.outside,
        "liberty-game search with pass (seki threshold at IL≥2)",
        race.outcome,
        race.winner,
        True,
        ("Hunter type 2: no eyes, at least two inside liberties",),
    )


def _type3(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    # Me-ari me-nashi: eye side counts OL+EL+IL; no-eye side counts OL.
    # Seki is not possible.
    if black.has_eye and not white.has_eye:
        b = black.outside + (black.eye_liberties or black.eye_size) + shared
        w = white.outside
    else:
        b = black.outside
        w = white.outside + (white.eye_liberties or white.eye_size) + shared
    outcome, winner = _compare_counts(b, w, seki_if_second_ahead=False, to_move=to_move, favourite=None)
    return HunterClassification(
        HunterType.ONE_EYE_VS_NO_EYE,
        b,
        w,
        "eye: OL+EL+IL vs no-eye: OL; seki impossible",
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
    # Group with more OL+EL lives. The other adds IL: equal → sente,
    # fewer → dies, more → seki.
    b_ex, w_ex = black.exclusive, white.exclusive
    if b_ex > w_ex:
        favourite: SideName = "black"
        b_count, w_count = b_ex, w_ex + shared
    elif w_ex > b_ex:
        favourite = "white"
        b_count, w_count = b_ex + shared, w_ex
    else:
        favourite = None
        b_count, w_count = b_ex, w_ex
    if favourite is None:
        # Tied OL+EL. Eyed groups seki with ≥1 shared liberty; otherwise
        # sente kills. Example 1 of small-vs-small: 2 EL each, IL=1 → seki.
        if shared >= 1:
            outcome, winner = Outcome.SEKI, None
        else:
            outcome, winner = _compare_counts(
                b_count, w_count, seki_if_second_ahead=False, to_move=to_move, favourite=None
            )
    else:
        if b_count == w_count:
            outcome, winner = Outcome.UNSETTLED, None
        elif favourite == "black" and w_count > b_count:
            outcome, winner = Outcome.SEKI, None
        elif favourite == "white" and b_count > w_count:
            outcome, winner = Outcome.SEKI, None
        elif b_count > w_count:
            outcome, winner = Outcome.BLACK_WIN, "black"
        else:
            outcome, winner = Outcome.WHITE_WIN, "white"
    formula = (
        "more OL+EL lives; other adds IL "
        "(equal → sente, fewer → dies, more → seki)"
    )
    return HunterClassification(
        hunter_type,
        b_count,
        w_count,
        formula,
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


def _type5(
    black: SideEyes, white: SideEyes, shared: int, to_move: SideName
) -> HunterClassification:
    # Bigger eye counts the inside liberties. Seki is not possible.
    b_big = black.big_eye and (not white.big_eye or black.eye_size > white.eye_size)
    if b_big or (black.big_eye and not white.big_eye):
        b = black.exclusive + shared
        w = white.exclusive
    else:
        b = black.exclusive
        w = white.exclusive + shared
    outcome, winner = _compare_counts(b, w, seki_if_second_ahead=False, to_move=to_move, favourite=None)
    return HunterClassification(
        HunterType.BIG_VS_SMALLER,
        b,
        w,
        "bigger eye: OL+EL+IL vs smaller/no-big: OL+EL; seki impossible",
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
