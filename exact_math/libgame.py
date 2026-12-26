"""Abstract capturing-race game on liberty counts.

This is the class-0 / class-1 Müller model: exclusive liberties, shared
liberties, and optional eye liberties. Pass is legal. Two consecutive
passes end the local fight. Filling a shared liberty is legal when it
does not suicide, and filling the last shared liberty captures the
opponent after the opponent's stones come off the board.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from exact_math.board import BLACK, WHITE, OPPONENT


class Outcome(str, Enum):
    BLACK_WIN = "black_win"
    WHITE_WIN = "white_win"
    SEKI = "seki"
    UNSETTLED = "unsettled"


@dataclass(frozen=True)
class LibState:
    black_excl: int
    white_excl: int
    shared: int
    black_eye: int = 0
    white_eye: int = 0
    to_move: int = BLACK
    passes: int = 0
    captured: int = 0

    def liberties(self, color: int) -> int:
        if self.captured == color:
            return 0
        if color == BLACK:
            return self.black_excl + self.shared + self.black_eye
        return self.white_excl + self.shared + self.white_eye

    def key(self) -> tuple[int, ...]:
        return (
            self.black_excl,
            self.white_excl,
            self.shared,
            self.black_eye,
            self.white_eye,
            self.to_move,
            self.passes,
            self.captured,
        )


def _replace(state: LibState, **changes: int) -> LibState:
    data = {
        "black_excl": state.black_excl,
        "white_excl": state.white_excl,
        "shared": state.shared,
        "black_eye": state.black_eye,
        "white_eye": state.white_eye,
        "to_move": state.to_move,
        "passes": state.passes,
        "captured": state.captured,
    }
    data.update(changes)
    return LibState(**data)


def terminal_outcome(state: LibState) -> Outcome | None:
    if state.captured == BLACK:
        return Outcome.WHITE_WIN
    if state.captured == WHITE:
        return Outcome.BLACK_WIN
    if state.liberties(BLACK) <= 0 and state.liberties(WHITE) > 0:
        return Outcome.WHITE_WIN
    if state.liberties(WHITE) <= 0 and state.liberties(BLACK) > 0:
        return Outcome.BLACK_WIN
    if state.passes >= 2:
        return Outcome.SEKI
    return None


def apply_fill_exclusive(state: LibState, target: int) -> LibState | None:
    """Current player fills one exclusive liberty of `target`."""
    mover = state.to_move
    if target == BLACK:
        if state.black_excl <= 0:
            return None
        nxt = _replace(state, black_excl=state.black_excl - 1, to_move=OPPONENT[mover], passes=0)
    else:
        if state.white_excl <= 0:
            return None
        nxt = _replace(state, white_excl=state.white_excl - 1, to_move=OPPONENT[mover], passes=0)
    return _after_move(state, nxt, mover)


def apply_fill_eye(state: LibState, target: int) -> LibState | None:
    mover = state.to_move
    if target == BLACK:
        if state.black_eye <= 0:
            return None
        nxt = _replace(state, black_eye=state.black_eye - 1, to_move=OPPONENT[mover], passes=0)
    else:
        if state.white_eye <= 0:
            return None
        nxt = _replace(state, white_eye=state.white_eye - 1, to_move=OPPONENT[mover], passes=0)
    return _after_move(state, nxt, mover)


def apply_fill_shared(state: LibState) -> LibState | None:
    if state.shared <= 0:
        return None
    mover = state.to_move
    nxt = _replace(state, shared=state.shared - 1, to_move=OPPONENT[mover], passes=0)
    return _after_move(state, nxt, mover, filled_shared=True)


def apply_pass(state: LibState) -> LibState:
    return _replace(state, to_move=OPPONENT[state.to_move], passes=state.passes + 1)


def _after_move(
    before: LibState,
    after: LibState,
    mover: int,
    filled_shared: bool = False,
) -> LibState | None:
    opp = OPPONENT[mover]
    mover_libs = after.liberties(mover)
    opp_libs = after.liberties(opp)
    if opp_libs <= 0:
        # Opponent is captured. If the mover also has 0, capture still
        # succeeds when the last shared liberty came off: captured stones
        # restore liberties under the capturing stone.
        if mover_libs <= 0 and not filled_shared:
            return None
        # Captured stones come off first, so the capturing stone is alive
        # even if the last shared liberty was just filled.
        return _replace(after, captured=opp)
    if mover_libs <= 0:
        return None
    return after


def legal_actions(state: LibState) -> list[tuple[str, LibState]]:
    if terminal_outcome(state) is not None:
        return []
    actions: list[tuple[str, LibState]] = []
    opp = OPPONENT[state.to_move]
    filled = apply_fill_exclusive(state, opp)
    if filled is not None:
        actions.append(("fill_opponent_exclusive", filled))
    filled_eye = apply_fill_eye(state, opp)
    if filled_eye is not None:
        actions.append(("fill_opponent_eye", filled_eye))
    # Filling own exclusive or own eye is legal but usually idle; include
    # them so the graph is complete.
    own_ex = apply_fill_exclusive(state, state.to_move)
    if own_ex is not None:
        actions.append(("fill_own_exclusive", own_ex))
    shared = apply_fill_shared(state)
    if shared is not None:
        actions.append(("fill_shared", shared))
    actions.append(("pass", apply_pass(state)))
    return actions


def evaluate_state(state: LibState) -> Outcome:
    """Search the liberty game with pass and cycle detection.

    Ranking for the player to move: own win > seki > own loss.
    A cycle in which both groups remain alive is seki, not a forced loss.
    """
    value, _ = _search(state, frozenset(), {})
    if value == Outcome.SEKI:
        black_first = _force_win(state_with_to_move(state, BLACK), BLACK)
        white_first = _force_win(state_with_to_move(state, WHITE), WHITE)
        if black_first or white_first:
            return Outcome.UNSETTLED
    return value


def state_with_to_move(state: LibState, color: int) -> LibState:
    return _replace(state, to_move=color, passes=0)


def _force_win(state: LibState, color: int) -> bool:
    outcome = evaluate_forced(state)
    return (color == BLACK and outcome == Outcome.BLACK_WIN) or (
        color == WHITE and outcome == Outcome.WHITE_WIN
    )


def evaluate_forced(state: LibState) -> Outcome:
    value, _ = _search(state, frozenset(), {})
    return value


def _rank(outcome: Outcome, color: int) -> int:
    if outcome == Outcome.SEKI or outcome == Outcome.UNSETTLED:
        return 1
    if color == BLACK:
        return 2 if outcome == Outcome.BLACK_WIN else 0
    return 2 if outcome == Outcome.WHITE_WIN else 0


def _search(
    state: LibState,
    path: frozenset[tuple[int, ...]],
    memo: dict[tuple[int, ...], Outcome],
) -> tuple[Outcome, bool]:
    terminal = terminal_outcome(state)
    if terminal is not None:
        return terminal, True
    key = state.key()
    if key in path:
        # Cycle: both groups still have liberties, otherwise we would
        # already have terminated. Neither side has been captured.
        return Outcome.SEKI, True
    if key in memo:
        return memo[key], True

    mover = state.to_move
    best = Outcome.WHITE_WIN if mover == BLACK else Outcome.BLACK_WIN
    best_rank = -1
    next_path = path | {key}
    for _name, nxt in legal_actions(state):
        outcome, _ok = _search(nxt, next_path, memo)
        rank = _rank(outcome, mover)
        if rank > best_rank:
            best_rank = rank
            best = outcome
        if best_rank == 2:
            break
    memo[key] = best
    return best, True


def naive_no_pass_outcome(state: LibState) -> Outcome:
    """Minimax that forbids pass and treats 'no capturing move' as seki.

    This is the modelling error the seki detector must not repeat: in a
    seki both sides have moves, and those moves lose.
    """
    return _naive(state, frozenset())


def _naive(state: LibState, path: frozenset[tuple[int, ...]]) -> Outcome:
    terminal = terminal_outcome(state)
    if terminal is not None and terminal != Outcome.SEKI:
        return terminal
    if state.passes >= 2:
        return Outcome.SEKI
    key = state.key()
    if key in path:
        return Outcome.SEKI
    mover = state.to_move
    capturing: list[LibState] = []
    for name, nxt in legal_actions(state):
        if name == "pass":
            continue
        capturing.append(nxt)
    if not capturing:
        return Outcome.SEKI
    next_path = path | {key}
    outcomes = [_naive(nxt, next_path) for nxt in capturing]
    if mover == BLACK:
        if Outcome.BLACK_WIN in outcomes:
            return Outcome.BLACK_WIN
        if Outcome.SEKI in outcomes:
            return Outcome.SEKI
        return Outcome.WHITE_WIN
    if Outcome.WHITE_WIN in outcomes:
        return Outcome.WHITE_WIN
    if Outcome.SEKI in outcomes:
        return Outcome.SEKI
    return Outcome.BLACK_WIN
