"""Ruleset-aware scoring: area vs territory, seki eyes load-bearing.

Sensei's Library, *Counting Points in Seki* and *Logical proof of the
equivalence of territory and area scoring*:

- Typical **area** scoring counts eye points in seki (and the opponent's
  stone-point). Typical **territory** scoring does not.
- Independently alive eyes still count under both rulesets. Only eyes
  that belong to groups living in seki are split by the ruleset flag.
- Equivalence theorem, three hypotheses: no handicap, no play after the
  opponent passed, **no sekis with eyes**. Then:
    White last move  ⇒  territory score = area score
    Black last move  ⇒  territory = area − 1
  (Black better under area, White under territory.)

This module scores a settled board. Dead stones are assumed already
removed. Identifying which empty points are seki eyes is life-and-death
status and is supplied by the caller as `seki_eyes`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Literal

from exact_math.board import BLACK, EMPTY, WHITE, Board, Point, empty_region, surrounding_colors

Ruleset = Literal["area", "territory"]
SideName = Literal["black", "white"]


@dataclass(frozen=True)
class ScoreReport:
    ruleset: Ruleset
    black: float
    white: float
    black_stones: int
    white_stones: int
    black_territory: int
    white_territory: int
    black_seki_eyes: int
    white_seki_eyes: int
    dame: int
    komi: float
    last_move: SideName | None
    notes: tuple[str, ...]

    @property
    def margin(self) -> float:
        return self.black - self.white


@dataclass(frozen=True)
class EquivalenceReport:
    hypotheses_hold: bool
    area_margin: float
    territory_margin: float
    predicted_gap: int
    matches_theorem: bool
    reason: str


def count_stones(board: Board) -> tuple[int, int]:
    black = sum(1 for p in board.points() if board.get(*p) == BLACK)
    white = sum(1 for p in board.points() if board.get(*p) == WHITE)
    return black, white


def _owner(colors: set[int]) -> int | None:
    owned = colors - {EMPTY}
    if owned == {BLACK}:
        return BLACK
    if owned == {WHITE}:
        return WHITE
    return None


def territory_regions(
    board: Board,
    *,
    seki_eyes: Iterable[Point] = (),
) -> tuple[int, int, int, int, int]:
    """Owner-surrounded empty regions, plus dame.

    `seki_eyes` are empty points of groups living in seki. They are
    tallied separately so territory scoring can drop them while area
    scoring still counts them. Dame (empty regions touching both colours,
    or neither) never score under either ruleset.
    """
    seki = frozenset(seki_eyes)
    seen: set[Point] = set()
    black_t = white_t = black_seki = white_seki = dame = 0
    for point in board.points():
        if board.get(*point) != EMPTY or point in seen:
            continue
        region = empty_region(board, point)
        seen.update(region)
        owner = _owner(surrounding_colors(board, region))
        if owner is None:
            dame += len(region)
            continue
        is_seki_eye = bool(region & seki)
        if owner == BLACK:
            if is_seki_eye:
                black_seki += len(region)
            else:
                black_t += len(region)
        elif is_seki_eye:
            white_seki += len(region)
        else:
            white_t += len(region)
    return black_t, white_t, black_seki, white_seki, dame


def score_board(
    board: Board,
    *,
    ruleset: Ruleset = "territory",
    seki_eyes: Iterable[Point] = (),
    komi: float = 0.0,
    last_move: SideName | None = None,
    handicap: int = 0,
    black_prisoners: int = 0,
    white_prisoners: int = 0,
) -> ScoreReport:
    if ruleset not in ("area", "territory"):
        raise ValueError(f"unknown ruleset {ruleset!r}")
    black_stones, white_stones = count_stones(board)
    black_t, white_t, black_seki, white_seki, dame = territory_regions(
        board, seki_eyes=seki_eyes
    )
    notes: list[str] = []
    if ruleset == "area":
        # Area: stones + surrounded empty, including seki eyes.
        # Prisoners do not add: captured stones are already off the board.
        black = black_stones + black_t + black_seki
        white = white_stones + white_t + white_seki + komi
        notes.append("area scoring counts seki eye points")
        notes.append("area scoring counts living stones, including seki stones")
    else:
        # Territory: surrounded empty + prisoners; seki eyes are dame.
        # SL proof notation: territory result = Be+Wc-We-Bc.
        black = black_t + black_prisoners
        white = white_t + white_prisoners + komi
        notes.append("territory scoring does not count seki eye points")
        if black_seki or white_seki:
            notes.append(
                f"dropped seki eyes: black {black_seki}, white {white_seki}"
            )
    if handicap:
        notes.append(f"handicap {handicap} is outside the equivalence theorem")
    return ScoreReport(
        ruleset=ruleset,
        black=float(black),
        white=float(white),
        black_stones=black_stones,
        white_stones=white_stones,
        black_territory=black_t,
        white_territory=white_t,
        black_seki_eyes=black_seki,
        white_seki_eyes=white_seki,
        dame=dame,
        komi=komi,
        last_move=last_move,
        notes=tuple(notes),
    )


def area_minus_territory_gap(
    board: Board,
    *,
    seki_eyes: Iterable[Point] = (),
    last_move: SideName | None,
    handicap: int = 0,
    play_after_pass: bool = False,
    komi: float = 0.0,
    black_prisoners: int = 0,
    white_prisoners: int = 0,
) -> EquivalenceReport:
    """Check the SL equivalence theorem.

    Predicted Black-minus-White gap (area − territory), in points:
    no seki-with-eyes, no handicap, no play after pass:
      White last → 0
      Black last → +1  (Black better under area)
    """
    seki = tuple(seki_eyes)
    area = score_board(
        board, ruleset="area", seki_eyes=seki, last_move=last_move, komi=komi, handicap=handicap
    )
    territory = score_board(
        board,
        ruleset="territory",
        seki_eyes=seki,
        last_move=last_move,
        komi=komi,
        handicap=handicap,
        black_prisoners=black_prisoners,
        white_prisoners=white_prisoners,
    )
    has_seki_eyes = (area.black_seki_eyes + area.white_seki_eyes) > 0
    hypotheses = (handicap == 0) and (not play_after_pass) and (not has_seki_eyes)
    if last_move == "white":
        predicted = 0
        reason = "White last move ⇒ territory = area"
    elif last_move == "black":
        predicted = 1
        reason = "Black last move ⇒ territory = area − 1 (Black better under area)"
    else:
        predicted = 0
        reason = "last move unknown; theorem does not apply"
        hypotheses = False
    if has_seki_eyes:
        reason = "seki with eyes: hypothesis fails, area counts them, territory does not"
    if handicap:
        reason = "handicap: theorem does not apply"
    if play_after_pass:
        reason = "play after opponent passed: theorem does not apply"
    gap = area.margin - territory.margin
    matches = hypotheses and gap == predicted
    if not hypotheses:
        matches = False
    return EquivalenceReport(
        hypotheses_hold=hypotheses,
        area_margin=area.margin,
        territory_margin=territory.margin,
        predicted_gap=predicted,
        matches_theorem=matches,
        reason=reason,
    )
