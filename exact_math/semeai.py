"""Capturing-race calculator.

The engine is Müller's generalized semeai framework plus Nakamura's
cooling-by-2 evaluation of liberty games. The classic Δ ≥ F formula is
not used as the decision procedure: Jasiek's Capturing Races 1 documents
gaps in that formula (approach vs fighting liberties, equal counts that
are not unsettled, inside liberties that do not always protect the
underdog). Shared-liberty fights are settled by searching the liberty
game with pass and seki fixed-point detection.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Literal

from exact_math.board import BLACK, WHITE
from exact_math.cgt import (
    GameValue,
    adjustment_for_attacker,
    cool_by_two,
    negate,
    outcome_vs_zero,
)
from exact_math.eyes import EyeClassification
from exact_math.libgame import LibState, Outcome, evaluate_state
from exact_math.seki import detect_seki_from_liberties

SideName = Literal["black", "white"]


@dataclass(frozen=True)
class SideSpec:
    exclusive: int | GameValue
    eye: EyeClassification | None = None
    eye_liberties: int = 0
    name: SideName = "black"


@dataclass(frozen=True)
class RaceResult:
    outcome: Outcome
    winner: SideName | None
    method: str
    black_exclusive: GameValue
    white_exclusive: GameValue
    shared: int
    cooled_black: GameValue | None
    cooled_white: GameValue | None
    attacker: SideName | None
    defender: SideName | None
    f_value: int | None
    notes: tuple[str, ...]


def _eye_libs(side: SideSpec) -> int:
    if side.eye_liberties:
        return side.eye_liberties
    if side.eye is None:
        return 0
    if side.eye.effective_liberties is not None:
        return side.eye.effective_liberties
    return side.eye.size


def _has_eye(side: SideSpec) -> bool:
    return _eye_libs(side) > 0 or (side.eye is not None and side.eye.status == "alive")


def _as_int_or_none(value: int | GameValue) -> int | None:
    if isinstance(value, int):
        return value
    if isinstance(value, Fraction):
        return int(value) if value == int(value) else None
    return None


def evaluate_liberty_race(
    black_exclusive: int,
    white_exclusive: int,
    shared: int,
    *,
    black_eye: int = 0,
    white_eye: int = 0,
    to_move: str = "black",
) -> RaceResult:
    """Evaluate a plain-liberty capturing race by game search.

    Pass is legal. Seki is a fixed point where both players prefer the
    other to move first. This is the path used for the Sensei's Library
    No-Eye-vs-No-Eye diagrams.
    """
    color = BLACK if to_move == "black" else WHITE
    state = LibState(
        black_excl=black_exclusive,
        white_excl=white_exclusive,
        shared=shared,
        black_eye=black_eye,
        white_eye=white_eye,
        to_move=color,
    )
    seki = detect_seki_from_liberties(state)
    outcome = seki.outcome
    notes = [
        "plain liberty game search with pass and cycle/fixed-point detection",
        "position classified from both sides to move, not from one forced turn",
        "classic Δ≥F is not the decision procedure",
    ]
    if seki.is_seki:
        notes.append("seki detector: mutual zugzwang fixed point")
    elif seki.unsettled:
        notes.append("sente decides")
    winner: SideName | None
    if outcome == Outcome.BLACK_WIN:
        winner = "black"
    elif outcome == Outcome.WHITE_WIN:
        winner = "white"
    else:
        winner = None
    attacker, defender, f_value = _mueller_roles(
        black_exclusive, white_exclusive, shared, black_eye, white_eye
    )
    return RaceResult(
        outcome=outcome,
        winner=winner,
        method="muller-liberty-game",
        black_exclusive=black_exclusive,
        white_exclusive=white_exclusive,
        shared=shared,
        cooled_black=black_exclusive,
        cooled_white=white_exclusive,
        attacker=attacker,
        defender=defender,
        f_value=f_value,
        notes=tuple(notes),
    )


def evaluate_capturing_race(
    black: SideSpec,
    white: SideSpec,
    shared: int,
    *,
    to_move: str = "black",
) -> RaceResult:
    """Evaluate a capturing race.

    Integer exclusive liberties use the liberty-game search. Non-integer
    exclusive liberties are cooled by 2 (Nakamura) and compared with
    Müller's shared-liberty threshold F.
    """
    b_eye = _eye_libs(black)
    w_eye = _eye_libs(white)
    b_int = _as_int_or_none(black.exclusive)
    w_int = _as_int_or_none(white.exclusive)
    if b_int is not None and w_int is not None:
        return evaluate_liberty_race(
            b_int,
            w_int,
            shared,
            black_eye=b_eye,
            white_eye=w_eye,
            to_move=to_move,
        )

    cooled_b = cool_by_two(black.exclusive)
    cooled_w = cool_by_two(white.exclusive)
    attacker, defender, f_value = _mueller_roles_from_eyes(black, white, shared)
    # Nakamura extended formula: attacker wins if the cooled adjustment
    # covers F. F is S if the defender has an eye or S = 0, else S - 1.
    if attacker == "black":
        advantage = adjustment_for_attacker(cooled_b, "black") - adjustment_for_attacker(
            cooled_w, "white"
        )
        # Compare cooled difference against 0 after F is paid by the attacker.
        cooled_diff = _numeric_or_game_diff(cooled_b, cooled_w)
    else:
        advantage = adjustment_for_attacker(cooled_w, "white") - adjustment_for_attacker(
            cooled_b, "black"
        )
        cooled_diff = _numeric_or_game_diff(cooled_w, cooled_b)

    notes = [
        "Nakamura cooling by 2 on non-plain liberty games",
        "Müller attacker/defender and F from eye status and shared liberties",
        "classic Δ≥F on raw liberty counts is not the decision procedure",
    ]
    outcome, winner = _outcome_from_cooled(
        attacker, advantage, f_value or 0, cooled_diff, to_move
    )
    return RaceResult(
        outcome=outcome,
        winner=winner,
        method="nakamura-cooling-by-2",
        black_exclusive=black.exclusive,
        white_exclusive=white.exclusive,
        shared=shared,
        cooled_black=cooled_b,
        cooled_white=cooled_w,
        attacker=attacker,
        defender=defender,
        f_value=f_value,
        notes=tuple(notes),
    )


def _numeric_or_game_diff(left: GameValue, right: GameValue) -> GameValue:
    if isinstance(left, (int, Fraction)) and isinstance(right, (int, Fraction)):
        return Fraction(left) - Fraction(right)
    from exact_math.cgt import add

    return add(left, negate(right))


def _outcome_from_cooled(
    attacker: SideName,
    advantage: Fraction,
    f_value: int,
    cooled_diff: GameValue,
    to_move: str,
) -> tuple[Outcome, SideName | None]:
    # If the cooled difference is a number, the attacker needs that
    # advantage to cover F. Equality is the unsettled case.
    if isinstance(cooled_diff, (int, Fraction)):
        delta = Fraction(cooled_diff)
        if delta > f_value:
            winner: SideName = attacker
            return (Outcome.BLACK_WIN if winner == "black" else Outcome.WHITE_WIN), winner
        if delta < f_value:
            # Attacker fails. Without a searched seki witness, report the
            # defender as winning the race only when F cannot produce seki.
            if f_value <= 0:
                defender: SideName = "white" if attacker == "black" else "black"
                return (
                    Outcome.BLACK_WIN if defender == "black" else Outcome.WHITE_WIN,
                    defender,
                )
            return Outcome.SEKI, None
        return Outcome.UNSETTLED, None

    verdict = outcome_vs_zero(cooled_diff)
    if verdict == "black":
        winner = attacker
        return (Outcome.BLACK_WIN if winner == "black" else Outcome.WHITE_WIN), winner
    if verdict == "white":
        return Outcome.SEKI, None
    return Outcome.UNSETTLED, None


def _mueller_roles(
    black_excl: int,
    white_excl: int,
    shared: int,
    black_eye: int,
    white_eye: int,
) -> tuple[SideName | None, SideName | None, int | None]:
    black = SideSpec(black_excl, eye_liberties=black_eye, name="black")
    white = SideSpec(white_excl, eye_liberties=white_eye, name="white")
    return _mueller_roles_from_eyes(black, white, shared)


def _mueller_roles_from_eyes(
    black: SideSpec,
    white: SideSpec,
    shared: int,
) -> tuple[SideName | None, SideName | None, int | None]:
    b_eye = _has_eye(black)
    w_eye = _has_eye(white)
    b_libs = _as_int_or_none(black.exclusive)
    w_libs = _as_int_or_none(white.exclusive)

    if b_eye and not w_eye:
        attacker, defender = "white", "black"
    elif w_eye and not b_eye:
        attacker, defender = "black", "white"
    elif b_libs is not None and w_libs is not None:
        if b_libs > w_libs:
            attacker, defender = "black", "white"
        elif w_libs > b_libs:
            attacker, defender = "white", "black"
        else:
            attacker, defender = None, None
    else:
        attacker, defender = None, None

    defender_has_eye = (defender == "black" and b_eye) or (defender == "white" and w_eye)
    if shared == 0:
        f_value = 0
    elif defender_has_eye:
        f_value = shared
    else:
        f_value = shared - 1
    return attacker, defender, f_value
