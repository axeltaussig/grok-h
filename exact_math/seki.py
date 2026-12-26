"""Seki detector.

Seki is a strategic cycle / fixed point: both sides want the other to
move first. Modelling it as "no good move exists" is wrong, and plain
minimax without pass gets it wrong because the player to move is forced
into a losing fill. This detector searches the local game graph with
pass allowed, treats a pass-pass rest point with both groups alive as
seki, and returns an explicit inconclusive / search_incomplete status
when a depth, time, or cycle cutoff stops the search before that rest
point is proved.

Ruleset: this module does not model ruleset variation (Japanese 1989 /
AGA / Tromp-Taylor / Ing / superko). Status is computed under a single
ruleset-agnostic model.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from enum import Enum

from exact_math.board import BLACK, OPPONENT, WHITE, Board, Point, neighbors
from exact_math.libgame import (
    LibState,
    Outcome,
    evaluate_forced,
    naive_no_pass_outcome,
    state_with_to_move,
)


class SekiOutcome(str, Enum):
    """Board-search status, including an incomplete-search verdict.

    ``inconclusive`` / ``search_incomplete`` is distinct from seki,
    unsettled, black_win, and white_win. Hitting a depth, time, or cycle
    cutoff must never be reported as seki.
    """

    BLACK_WIN = "black_win"
    WHITE_WIN = "white_win"
    SEKI = "seki"
    UNSETTLED = "unsettled"
    INCONCLUSIVE = "inconclusive"
    SEARCH_INCOMPLETE = "search_incomplete"


INCONCLUSIVE = SekiOutcome.INCONCLUSIVE
SEARCH_INCOMPLETE = SekiOutcome.SEARCH_INCOMPLETE


def _is_incomplete(outcome: object) -> bool:
    value = getattr(outcome, "value", outcome)
    return value in {INCONCLUSIVE.value, SEARCH_INCOMPLETE.value}


@dataclass(frozen=True)
class SekiReport:
    """Result of a seki check.

    Does not model ruleset variation (Japanese 1989 / AGA / Tromp-Taylor /
    Ing / superko). Status is computed under a single ruleset-agnostic
    model. A depth, time, or cycle cutoff sets ``outcome`` to
    ``inconclusive`` and ``search_incomplete`` to True; that verdict is
    not seki.
    """

    is_seki: bool
    unsettled: bool
    outcome: Outcome | SekiOutcome
    reason: str
    cycle_detected: bool
    fixed_point: bool
    naive_minimax: Outcome | SekiOutcome | None = None
    search_incomplete: bool = False


def detect_seki_from_liberties(state: LibState) -> SekiReport:
    black_view = evaluate_forced(state_with_to_move(state, BLACK))
    white_view = evaluate_forced(state_with_to_move(state, WHITE))
    naive = naive_no_pass_outcome(state)

    black_can_win = black_view == Outcome.BLACK_WIN
    white_can_win = white_view == Outcome.WHITE_WIN
    both_alive_now = state.liberties(BLACK) > 0 and state.liberties(WHITE) > 0

    if black_can_win and white_can_win:
        return SekiReport(
            is_seki=False,
            unsettled=True,
            outcome=Outcome.UNSETTLED,
            reason="sente decides: each side wins if it moves first",
            cycle_detected=False,
            fixed_point=False,
            naive_minimax=naive,
        )
    if black_can_win or white_can_win:
        winner = Outcome.BLACK_WIN if black_can_win else Outcome.WHITE_WIN
        # One side wins even if the other moves first: settled kill, unless
        # the other side can still force seki on move. Check both views.
        if black_view == Outcome.SEKI or white_view == Outcome.SEKI:
            return SekiReport(
                is_seki=False,
                unsettled=True,
                outcome=Outcome.UNSETTLED,
                reason="one side can kill with sente; the other can make seki",
                cycle_detected=False,
                fixed_point=False,
                naive_minimax=naive,
            )
        return SekiReport(
            is_seki=False,
            unsettled=False,
            outcome=winner,
            reason="one side can force a capture",
            cycle_detected=False,
            fixed_point=False,
            naive_minimax=naive,
        )

    # Neither side can force a capture. If both groups are alive, this is
    # the seki fixed point: moving first loses or returns to the same rest.
    is_seki = both_alive_now and black_view == Outcome.SEKI and white_view == Outcome.SEKI
    return SekiReport(
        is_seki=is_seki,
        unsettled=False,
        outcome=Outcome.SEKI if is_seki else black_view,
        reason=(
            "neither side can force a capture; pass-pass is a mutual-life fixed point"
            if is_seki
            else "no seki fixed point"
        ),
        cycle_detected=True,
        fixed_point=is_seki,
        naive_minimax=naive,
    )


def detect_seki(
    board: Board,
    *,
    black_group: Point | None = None,
    white_group: Point | None = None,
    to_move: str = "black",
    max_depth: int = 16,
    max_seconds: float | None = None,
) -> SekiReport:
    """Detect seki on a small board by searching with pass and repetition.

    Does not model ruleset variation (Japanese 1989 / AGA / Tromp-Taylor /
    Ing / superko). Status is computed under a single ruleset-agnostic
    model.

    If the search hits its depth horizon, optional time limit, or a
    cycle cutoff before a pass-pass rest point is proved, the report is
    inconclusive / search_incomplete. That status is distinct from seki,
    unsettled, black_win, and white_win. A cutoff is never reported as
    seki.
    """
    color = BLACK if to_move == "black" else WHITE
    black_seeds = (black_group,) if black_group is not None else _essential_seeds(board, BLACK)
    white_seeds = (white_group,) if white_group is not None else _essential_seeds(board, WHITE)
    if not black_seeds or not white_seeds:
        return SekiReport(
            False,
            False,
            Outcome.SEKI,
            "need one essential group of each colour",
            False,
            False,
        )

    searcher = _BoardSearch(
        board, black_seeds, white_seeds, max_depth, max_seconds=max_seconds
    )
    black_first = searcher.evaluate(board, BLACK, 0, frozenset())
    white_first = searcher.evaluate(board, WHITE, 0, frozenset())
    naive = searcher.naive(board, color, 0, frozenset())

    if _is_incomplete(black_first) or _is_incomplete(white_first):
        return SekiReport(
            False,
            False,
            INCONCLUSIVE,
            (
                "search_incomplete: depth, time, or cycle cutoff reached "
                "before a resolved seki, unsettled, or win verdict"
            ),
            searcher.saw_cycle,
            False,
            naive,
            search_incomplete=True,
        )
    if black_first == Outcome.BLACK_WIN and white_first == Outcome.WHITE_WIN:
        return SekiReport(
            False,
            True,
            Outcome.UNSETTLED,
            "sente decides on the board search",
            searcher.saw_cycle,
            False,
            naive,
        )
    if black_first == Outcome.SEKI and white_first == Outcome.SEKI:
        return SekiReport(
            True,
            False,
            Outcome.SEKI,
            "board search: neither side can force a capture; pass-pass is stable",
            searcher.saw_cycle,
            True,
            naive,
        )
    if black_first == Outcome.BLACK_WIN or white_first == Outcome.WHITE_WIN:
        if black_first == Outcome.SEKI or white_first == Outcome.SEKI:
            return SekiReport(
                False,
                True,
                Outcome.UNSETTLED,
                "one side kills with sente; the other can hold seki",
                searcher.saw_cycle,
                False,
                naive,
            )
        winner = Outcome.BLACK_WIN if black_first == Outcome.BLACK_WIN else Outcome.WHITE_WIN
        return SekiReport(
            False,
            False,
            winner,
            "one side can force a capture on the board",
            searcher.saw_cycle,
            False,
            naive,
        )
    return SekiReport(
        False,
        False,
        black_first,
        "board search did not find a seki fixed point",
        searcher.saw_cycle,
        False,
        naive,
    )


def naive_minimax_no_pass(state: LibState) -> Outcome:
    return naive_no_pass_outcome(state)


def _first_group_seed(board: Board, color: int) -> Point | None:
    for group, _libs in board.groups(color):
        return next(iter(group))
    return None


def _shared_liberties(board: Board) -> frozenset[Point]:
    black_libs: set[Point] = set()
    white_libs: set[Point] = set()
    for _group, libs in board.groups(BLACK):
        black_libs.update(libs)
    for _group, libs in board.groups(WHITE):
        white_libs.update(libs)
    return frozenset(black_libs & white_libs)


def _group_touches_opponent(board: Board, group: frozenset[Point], color: int) -> bool:
    opponent = OPPONENT[color]
    for r, c in group:
        for nr, nc in neighbors(r, c, board.size):
            if board.get(nr, nc) == opponent:
                return True
    return False


def _essential_seeds(board: Board, color: int) -> tuple[Point, ...]:
    """Groups that share a liberty with, or touch, the opponent.

    Falling back to every group of that colour reopens the full-board
    search that hung the classic seki test. Prefer the local fight; if
    nothing touches, keep the first group only.
    """
    shared = _shared_liberties(board)
    seeds: list[Point] = []
    for group, libs in board.groups(color):
        if shared and not libs.isdisjoint(shared):
            seeds.append(next(iter(group)))
            continue
        if _group_touches_opponent(board, group, color):
            seeds.append(next(iter(group)))
    if seeds:
        return tuple(seeds)
    seed = _first_group_seed(board, color)
    return (seed,) if seed is not None else ()


class _BoardSearch:
    def __init__(
        self,
        root: Board,
        black_seeds: tuple[Point, ...],
        white_seeds: tuple[Point, ...],
        max_depth: int,
        max_seconds: float | None = None,
    ) -> None:
        self.root = root
        self.black_seeds = black_seeds
        self.white_seeds = white_seeds
        self.max_depth = max_depth
        self.max_seconds = max_seconds
        self.deadline = (
            None if max_seconds is None else time.monotonic() + max_seconds
        )
        self.saw_cycle = False
        self.saw_incomplete = False
        self.memo: dict[tuple, Outcome | SekiOutcome] = {}
        self.naive_memo: dict[tuple, Outcome | SekiOutcome] = {}

    def _time_up(self) -> bool:
        return self.deadline is not None and time.monotonic() >= self.deadline

    def _cutoff(self, *, cycle: bool = False) -> SekiOutcome:
        if cycle:
            self.saw_cycle = True
        self.saw_incomplete = True
        return INCONCLUSIVE

    def evaluate(
        self,
        board: Board,
        to_move: int,
        passes: int,
        path: frozenset[tuple],
    ) -> Outcome | SekiOutcome:
        status = self._status(board)
        if status is not None:
            return status
        if passes >= 2:
            return Outcome.SEKI
        remaining = self.max_depth - len(path)
        key = (board.key(), to_move, passes, remaining)
        path_key = (board.key(), to_move, passes)
        if path_key in path:
            return self._cutoff(cycle=True)
        if key in self.memo:
            return self.memo[key]
        if remaining <= 0 or self._time_up():
            cutoff = self._cutoff()
            self.memo[key] = cutoff
            return cutoff

        mover = to_move
        best: Outcome | SekiOutcome = (
            Outcome.WHITE_WIN if mover == BLACK else Outcome.BLACK_WIN
        )
        best_rank = -1
        next_path = path | {path_key}

        pass_outcome = self.evaluate(board, OPPONENT[mover], passes + 1, next_path)
        best, best_rank = self._better(best, best_rank, pass_outcome, mover)

        for move in self._local_moves(board, mover):
            nxt = board.play(*move, mover)
            if nxt is None:
                continue
            outcome = self.evaluate(nxt, OPPONENT[mover], 0, next_path)
            best, best_rank = self._better(best, best_rank, outcome, mover)
            if best_rank == 3:
                break
        self.memo[key] = best
        return best

    def naive(
        self,
        board: Board,
        to_move: int,
        depth: int,
        path: frozenset[tuple],
    ) -> Outcome | SekiOutcome:
        status = self._status(board)
        if status is not None:
            return status
        key = (board.key(), to_move, depth)
        path_key = (board.key(), to_move)
        if path_key in path:
            cutoff = self._cutoff(cycle=True)
            self.naive_memo[key] = cutoff
            return cutoff
        if depth >= self.max_depth or self._time_up():
            cutoff = self._cutoff()
            self.naive_memo[key] = cutoff
            return cutoff
        if key in self.naive_memo:
            return self.naive_memo[key]
        moves = self._local_moves(board, to_move)
        if not moves:
            self.naive_memo[key] = Outcome.SEKI
            return Outcome.SEKI
        outcomes = []
        next_path = path | {path_key}
        for move in moves:
            nxt = board.play(*move, to_move)
            if nxt is None:
                continue
            outcomes.append(self.naive(nxt, OPPONENT[to_move], depth + 1, next_path))
        if not outcomes:
            result: Outcome | SekiOutcome = Outcome.SEKI
        elif to_move == BLACK:
            if Outcome.BLACK_WIN in outcomes:
                result = Outcome.BLACK_WIN
            elif any(_is_incomplete(item) for item in outcomes):
                result = INCONCLUSIVE
            elif Outcome.SEKI in outcomes:
                result = Outcome.SEKI
            else:
                result = Outcome.WHITE_WIN
        elif Outcome.WHITE_WIN in outcomes:
            result = Outcome.WHITE_WIN
        elif any(_is_incomplete(item) for item in outcomes):
            result = INCONCLUSIVE
        elif Outcome.SEKI in outcomes:
            result = Outcome.SEKI
        else:
            result = Outcome.BLACK_WIN
        self.naive_memo[key] = result
        return result

    def _status(self, board: Board) -> Outcome | None:
        black_alive = self._group_alive(board, BLACK)
        white_alive = self._group_alive(board, WHITE)
        if black_alive and white_alive:
            return None
        if (not black_alive) and (not white_alive):
            return Outcome.SEKI
        if not black_alive:
            return Outcome.WHITE_WIN
        return Outcome.BLACK_WIN

    def _seeds(self, color: int) -> tuple[Point, ...]:
        return self.black_seeds if color == BLACK else self.white_seeds

    def _group_alive(self, board: Board, color: int) -> bool:
        return any(board.get(*seed) == color for seed in self._seeds(color))

    def _essential_liberties(self, board: Board, color: int) -> frozenset[Point]:
        libs: set[Point] = set()
        seen_groups: set[frozenset[Point]] = set()
        for seed in self._seeds(color):
            if board.get(*seed) != color:
                continue
            group, group_libs = board.group_and_liberties(*seed)
            if group in seen_groups:
                continue
            seen_groups.add(group)
            libs.update(group_libs)
        return frozenset(libs)

    def _local_moves(self, board: Board, color: int) -> list[Point]:
        """Search shared liberties and liberties of tight fighting groups.

        A one-point wall can own many outside dame. Those dame do not
        decide a two-liberty seki, but branching on them makes the
        unmemoized game graph explode. Tight groups (few liberties) and
        shared liberties are the local fight.
        """
        candidates: set[Point] = set(_shared_liberties(board))
        for side in (BLACK, WHITE):
            seen_groups: set[frozenset[Point]] = set()
            for seed in self._seeds(side):
                if board.get(*seed) != side:
                    continue
                group, libs = board.group_and_liberties(*seed)
                if group in seen_groups:
                    continue
                seen_groups.add(group)
                if len(libs) <= 4:
                    candidates.update(libs)
        if not candidates:
            for side in (BLACK, WHITE):
                candidates.update(self._essential_liberties(board, side))
        moves: list[Point] = []
        for point in candidates:
            if board.play(*point, color) is not None:
                moves.append(point)
        return moves

    @staticmethod
    def _better(
        best: Outcome | SekiOutcome,
        best_rank: int,
        candidate: Outcome | SekiOutcome,
        mover: int,
    ) -> tuple[Outcome | SekiOutcome, int]:
        rank = 1
        if _is_incomplete(candidate):
            # Unresolved fights rank above pass-pass seki. Otherwise a
            # depth/cycle cutoff on the killing line is hidden by two
            # passes and reported as seki. A cutoff is never seki.
            rank = 2
        elif candidate == Outcome.SEKI or candidate == Outcome.UNSETTLED:
            rank = 1
        elif mover == BLACK:
            rank = 3 if candidate == Outcome.BLACK_WIN else 0
        else:
            rank = 3 if candidate == Outcome.WHITE_WIN else 0
        if rank > best_rank:
            return candidate, rank
        return best, best_rank
