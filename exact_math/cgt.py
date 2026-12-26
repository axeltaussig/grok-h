"""Combinatorial game values and Nakamura cooling by 2.

Capturing-race liberty counts are games, not always integers. Nakamura
shows that the cooling operator for these liberty games is cooling by 2,
unlike the cooling-by-1 used for Go endgames.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable, Union

Number = Union[int, Fraction]


def _as_fraction(value: Number) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


@dataclass(frozen=True)
class Game:
    """A short partizan combinatorial game {left | right}.

    A number is stored as `number` with empty option sets.
    """

    left: tuple["GameValue", ...] = ()
    right: tuple["GameValue", ...] = ()
    number: Fraction | None = None

    def is_number(self) -> bool:
        return self.number is not None

    def __repr__(self) -> str:
        if self.number is not None:
            return f"Num({self.number})"
        left = ", ".join(repr(opt) for opt in self.left) or ""
        right = ", ".join(repr(opt) for opt in self.right) or ""
        return "{" + left + " | " + right + "}"


GameValue = Union[Game, Number]


def game(left: Iterable[GameValue] = (), right: Iterable[GameValue] = ()) -> Game:
    return Game(tuple(_wrap(opt) for opt in left), tuple(_wrap(opt) for opt in right))


def number(value: Number) -> Game:
    return Game(number=_as_fraction(value))


def _wrap(value: GameValue) -> Game:
    if isinstance(value, Game):
        return value
    return number(value)


def _unwrap(value: Game) -> GameValue:
    if value.number is not None:
        return value.number
    return value


def _is_number(value: GameValue) -> bool:
    return not isinstance(value, Game) or value.is_number()


def _number_of(value: GameValue) -> Fraction:
    if isinstance(value, Game):
        if value.number is None:
            raise TypeError(f"{value!r} is not a number")
        return value.number
    return _as_fraction(value)


def cool(value: GameValue, temperature: Number) -> GameValue:
    """Cool a game by `temperature`.

    Numbers stay numbers. For G = {L | R},
    G_t = { L_t - t | R_t + t }, then simplified when the result is a number
    or a tinny switch {x | x}.
    """
    t = _as_fraction(temperature)
    return _unwrap(_cool_game(_wrap(value), t))


def cool_by_two(value: GameValue) -> GameValue:
    """Nakamura cooling: capturing-race liberty games cool by 2, not 1."""
    return cool(value, 2)


def _cool_game(g: Game, t: Fraction) -> Game:
    if g.is_number():
        return g
    left = tuple(_cool_game(_wrap(opt), t) for opt in g.left)
    right = tuple(_cool_game(_wrap(opt), t) for opt in g.right)
    cooled_left = tuple(_add_number(opt, -t) for opt in left)
    cooled_right = tuple(_add_number(opt, t) for opt in right)
    return _simplify_cooled(cooled_left, cooled_right)


def _add_number(g: Game, delta: Fraction) -> Game:
    if g.is_number():
        return number(g.number + delta)  # type: ignore[operator]
    left = tuple(_add_number(_wrap(opt), delta) for opt in g.left)
    right = tuple(_add_number(_wrap(opt), delta) for opt in g.right)
    return Game(left, right)


def _simplify_cooled(left: tuple[Game, ...], right: tuple[Game, ...]) -> Game:
    if left and right and all(opt.is_number() for opt in left + right):
        best_left = max(opt.number for opt in left)  # type: ignore[type-var]
        best_right = min(opt.number for opt in right)  # type: ignore[type-var]
        if best_left == best_right:
            # {x | x} is x* ; Nakamura records the integer/mean part for sums.
            return number(best_left)
        if best_left < best_right:
            simplest = _simplest_number(best_left, best_right)
            if simplest is not None:
                return number(simplest)
    return Game(left, right)


def _simplest_number(lower: Fraction, upper: Fraction) -> Fraction | None:
    """Simplest number strictly between lower and upper, if one exists as a dyadic.

    Used only as a cooling simplification aid. Integers are preferred.
    """
    if lower >= upper:
        return None
    # Prefer an integer in (lower, upper).
    start = int(lower) + 1
    end = int(upper) if upper == int(upper) else int(upper) + 1
    for candidate in range(start, end):
        value = Fraction(candidate)
        if lower < value < upper:
            return value
    # Otherwise the average if it is dyadic enough for our slice.
    mid = (lower + upper) / 2
    if lower < mid < upper:
        return mid
    return None


def left_stop(value: GameValue) -> Fraction:
    g = _wrap(value)
    if g.is_number():
        return g.number  # type: ignore[return-value]
    if not g.left:
        return Fraction(-10**9)
    return max(right_stop(opt) for opt in g.left)


def right_stop(value: GameValue) -> Fraction:
    g = _wrap(value)
    if g.is_number():
        return g.number  # type: ignore[return-value]
    if not g.right:
        return Fraction(10**9)
    return min(left_stop(opt) for opt in g.right)


def outcome_vs_zero(value: GameValue) -> str:
    """Who wins G compared with 0, with Left = Black.

    Returns 'black', 'white', 'first', or 'second'.
    """
    winner_left_first = _left_wins(value, left_to_move=True)
    winner_right_first = _left_wins(value, left_to_move=False)
    if winner_left_first and winner_right_first:
        return "black"
    if (not winner_left_first) and (not winner_right_first):
        return "white"
    if winner_left_first and not winner_right_first:
        return "first"
    return "second"


def _left_wins(value: GameValue, left_to_move: bool) -> bool:
    g = _wrap(value)
    if g.is_number():
        return g.number > 0 or (g.number == 0 and not left_to_move)
    if left_to_move:
        if not g.left:
            return False
        return any(not _right_wins_after_left(opt) for opt in g.left)
    if not g.right:
        return True
    return all(_left_wins(opt, left_to_move=True) for opt in g.right)


def _right_wins_after_left(value: GameValue) -> bool:
    return not _left_wins(value, left_to_move=False)


def add(a: GameValue, b: GameValue) -> GameValue:
    """Disjunctive sum. Numbers add as numbers; otherwise options are expanded."""
    ga, gb = _wrap(a), _wrap(b)
    if ga.is_number() and gb.is_number():
        return ga.number + gb.number  # type: ignore[operator]
    left = tuple(add(opt, gb) for opt in ga.left) + tuple(add(ga, opt) for opt in gb.left)
    right = tuple(add(opt, gb) for opt in ga.right) + tuple(add(ga, opt) for opt in gb.right)
    return Game(tuple(_wrap(opt) for opt in left), tuple(_wrap(opt) for opt in right))


def negate(value: GameValue) -> GameValue:
    g = _wrap(value)
    if g.is_number():
        return -g.number  # type: ignore[operator]
    return Game(tuple(_wrap(negate(opt)) for opt in g.right), tuple(_wrap(negate(opt)) for opt in g.left))


def adjustment_for_attacker(cooled: GameValue, attacker: str) -> Fraction:
    """How far the attacker can push the cooled value on move.

    Black is Left and wants a larger value. White is Right and wants smaller.
    The adjustment is the stop the attacker can reach while keeping the move.
    """
    if attacker == "black":
        return left_stop(cooled)
    return -right_stop(cooled)
