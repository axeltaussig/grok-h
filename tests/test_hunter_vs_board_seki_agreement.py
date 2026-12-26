"""Cross-validate Hunter type 2 against the board-search seki detector.

Hunter type 2 (no eyes, at least two inside liberties) is decided in
`hunter_types.py` by the liberty-count formula Δ vs F = IL − 1.
`seki.py` decides the same question by searching the board with pass
and repetition. OL / EL / IL come from Worker E's
`exact_math.board_liberties` extractor.

Board search is ground truth. Hunter Type 2 is a fast heuristic for
clean enclosed races only. Mixed-corridor fights are outside that
model: exclusive liberties sit in the same connected region as shared
liberties, so the count cannot see approach-move geometry.

The 13 boards below are the empirical boundary. On those positions the
unguarded formula disagrees with board search. The Type 2 formula and
the board detector are left unchanged. Agreement tests pass by
asserting that the validity guard fires on those 13 cases, and that
enclosed no-eye races still agree.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations

from exact_math.board import EMPTY, Board
from exact_math.board_liberties import find_fighting_race, hunter_counts
from exact_math.hunter_types import (
    TYPE2_NOT_APPLICABLE,
    HunterType,
    SideEyes,
    classify_hunter_type,
    evaluate_hunter_fight,
    evaluate_hunter_fight_guarded,
)
from exact_math.libgame import Outcome
from exact_math.seki import detect_seki

# Board search is local and memoized, but mixed corridors still branch.
# Depth 16 covers the sampled fights (at most 8 empty points).
_MAX_DEPTH = 16
_MAX_EMPTIES = 8

# Round 3 Worker F: unguarded Type 2 returned seki on every board;
# board search returned unsettled except mixed_r3_35 (black_win).
TYPE2_MIXED_CORRIDOR_COUNTEREXAMPLES = (
    "mixed_r3_3",
    "mixed_r3_4",
    "mixed_r3_5",
    "mixed_r3_23",
    "mixed_r3_24",
    "mixed_r3_25",
    "mixed_r3_34",
    "mixed_r3_35",
    "mixed_r3_45",
    "mixed_hole2",
    "mixed_hole3",
    "mixed_hole4",
    "mixed_hole5",
)


CLASSIC_TWO_LIBERTY_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""

ENCLOSED_IL2 = """
XXXXXX
XOOOOX
XX..XX
XXXXXX
XXXXXX
XXXXXX
"""

ENCLOSED_IL3 = """
XXXXXX
X.OOOX
XX..XX
XXXXXX
XXXXXX
XXXXXX
"""

# Mixed corridor: exclusive liberties sit in a region that also touches
# the opponent, so the extractor reports OL rather than an eye.
MIXED_EQUAL_OL_SEKI = """
XXXXXXX
XOOOOOX
XO....X
XX.XXXX
XXXXXXX
XXXXXXX
XXXXXXX
"""

# Clean Type 2 with exclusive outside liberties that stay in a separate
# region from the shared inside liberties.
CLEAN_EXCLUSIVE_OUTSIDE = """
XXXXX.
XOOOO.
XX..X.
XXXXX.
XXXXX.
XXXXX.
"""


@dataclass(frozen=True)
class Type2Case:
    name: str
    board: Board
    black_outside: int
    white_outside: int
    shared: int
    hunter: Outcome
    board_search: Outcome
    applicable: bool
    formula: str
    unguarded_hunter: Outcome

    @property
    def agrees(self) -> bool:
        return self.applicable and self.hunter == self.board_search


def _board(diagram: str) -> Board:
    return Board.from_ascii(diagram)


def _from_rows(rows: list[list[str]]) -> Board:
    return Board.from_ascii("\n".join("".join(row) for row in rows))


def _empties(board: Board) -> int:
    return sum(board.get(*point) == EMPTY for point in board.points())


def _evaluate_type2(name: str, board: Board) -> Type2Case | None:
    """Return a Type 2 comparison, or None if the position is out of category."""
    if _empties(board) > _MAX_EMPTIES:
        return None
    race = find_fighting_race(board)
    if race is None:
        return None
    black_counts, white_counts, shared = hunter_counts(race)
    black = SideEyes(**black_counts)
    white = SideEyes(**white_counts)
    if classify_hunter_type(black, white, shared) != HunterType.NO_EYE_AT_LEAST_TWO_INSIDE:
        return None
    unguarded = evaluate_hunter_fight(black, white, shared)
    hunter = evaluate_hunter_fight_guarded(
        black,
        white,
        shared,
        board=board,
        black_exclusive_points=race.black.outside_points | race.black.eye_points,
        white_exclusive_points=race.white.outside_points | race.white.eye_points,
        shared_points=race.shared_points,
    )
    black_seed = next(iter(race.black.group))
    white_seed = next(iter(race.white.group))
    report = detect_seki(
        board,
        black_group=black_seed,
        white_group=white_seed,
        max_depth=_MAX_DEPTH,
    )
    return Type2Case(
        name=name,
        board=board,
        black_outside=black.outside,
        white_outside=white.outside,
        shared=shared,
        hunter=hunter.outcome,
        board_search=report.outcome,
        applicable=hunter.applicable,
        formula=hunter.formula,
        unguarded_hunter=unguarded.outcome,
    )


def generate_enclosed_races() -> list[tuple[str, Board]]:
    """Eyeless white chain under a black rim; shared liberties only."""
    samples: list[tuple[str, Board]] = []
    for inside, width in ((2, 6), (3, 6), (3, 7), (4, 7), (4, 8)):
        rows = [["X"] * width for _ in range(width)]
        for col in range(1, width - 1):
            rows[1][col] = "O"
        start = 1 + (width - 2 - inside) // 2
        for offset in range(inside):
            rows[2][start + offset] = "."
        samples.append((f"enclosed_il{inside}_w{width}", _from_rows(rows)))
    return samples


def generate_mixed_corridor_races() -> list[tuple[str, Board]]:
    """White L against a black surround, with a mixed liberty corridor.

    Row 2 holds the shared / exclusive corridor. Row 3 openings add
    exclusive black liberties that still sit in the same empty region,
    so they are outside liberties rather than eyes.
    """
    samples: list[tuple[str, Board]] = []
    for count in range(0, 4):
        for cols in combinations(range(2, 6), count):
            rows = [["X"] * 7 for _ in range(7)]
            for col in range(1, 6):
                rows[1][col] = "O"
            rows[2][1] = "O"
            for col in range(2, 6):
                rows[2][col] = "."
            for col in cols:
                rows[3][col] = "."
            label = "".join(str(col) for col in cols) or "none"
            samples.append((f"mixed_r3_{label}", _from_rows(rows)))
    for hole in range(1, 6):
        rows = [["X"] * 7 for _ in range(7)]
        for col in range(1, 6):
            rows[1][col] = "O"
        rows[1][hole] = "."
        rows[2][1] = "O"
        for col in range(2, 6):
            rows[2][col] = "."
        rows[3][2] = "."
        samples.append((f"mixed_hole{hole}", _from_rows(rows)))
    return samples


@lru_cache(maxsize=1)
def sample_type2_cases() -> tuple[Type2Case, ...]:
    named = [
        ("classic_two_liberty_seki", _board(CLASSIC_TWO_LIBERTY_SEKI)),
        ("enclosed_il2", _board(ENCLOSED_IL2)),
        ("enclosed_il3", _board(ENCLOSED_IL3)),
        ("mixed_equal_ol_seki", _board(MIXED_EQUAL_OL_SEKI)),
        ("clean_exclusive_outside", _board(CLEAN_EXCLUSIVE_OUTSIDE)),
    ]
    generated = generate_enclosed_races() + generate_mixed_corridor_races()
    seen: set[tuple[int, ...]] = set()
    cases: list[Type2Case] = []
    for name, board in named + generated:
        key = board.key()
        if key in seen:
            continue
        seen.add(key)
        case = _evaluate_type2(name, board)
        if case is not None:
            cases.append(case)
    return tuple(cases)


def _format_case(case: Type2Case) -> str:
    guard = "applicable" if case.applicable else "guard"
    return (
        f"{case.name}: IL={case.shared} OL_black={case.black_outside} "
        f"OL_white={case.white_outside} {guard} hunter={case.hunter.value} "
        f"unguarded={case.unguarded_hunter.value} "
        f"board={case.board_search.value}\n{case.board.ascii()}"
    )


def test_classic_enclosed_type2_seki_agrees():
    case = _evaluate_type2("classic_two_liberty_seki", _board(CLASSIC_TWO_LIBERTY_SEKI))
    assert case is not None
    assert case.shared == 2
    assert case.black_outside == 0
    assert case.white_outside == 0
    assert case.applicable
    assert case.hunter == Outcome.SEKI
    assert case.board_search == Outcome.SEKI
    assert case.agrees


def test_enclosed_generated_races_are_type2_and_agree():
    cases = []
    for name, board in generate_enclosed_races():
        case = _evaluate_type2(name, board)
        assert case is not None, name
        cases.append(case)
        assert case.applicable, name
        assert case.hunter == Outcome.SEKI
        assert case.agrees, _format_case(case)
    assert len(cases) >= 5


def test_clean_exclusive_outside_liberties_stay_applicable_and_agree():
    case = _evaluate_type2("clean_exclusive_outside", _board(CLEAN_EXCLUSIVE_OUTSIDE))
    assert case is not None
    assert case.black_outside or case.white_outside
    assert case.applicable
    assert case.agrees, _format_case(case)


def test_mixed_equal_outside_liberties_still_extracts_as_type2():
    case = _evaluate_type2("mixed_equal_ol_seki", _board(MIXED_EQUAL_OL_SEKI))
    assert case is not None
    race = find_fighting_race(case.board)
    assert race is not None
    assert not race.black.has_eye
    assert not race.white.has_eye
    assert case.shared >= 2
    black_counts, white_counts, shared = hunter_counts(race)
    kind = classify_hunter_type(SideEyes(**black_counts), SideEyes(**white_counts), shared)
    assert kind == HunterType.NO_EYE_AT_LEAST_TWO_INSIDE
    # Same mixed-corridor geometry as the 13 counterexamples, even though
    # the unguarded formula happens to match board search here.
    assert not case.applicable
    assert case.formula == TYPE2_NOT_APPLICABLE


def test_thirteen_mixed_corridor_counterexamples_fire_the_type2_guard():
    """The 13 Round 3 disagreements are outside Type 2's valid domain.

    Do not require Hunter to match the board on these fights. Require
    the guard to refuse the formula and ask for board search.
    """
    by_name = {case.name: case for case in sample_type2_cases()}
    missing = [name for name in TYPE2_MIXED_CORRIDOR_COUNTEREXAMPLES if name not in by_name]
    assert not missing, f"sampler dropped counterexamples: {missing}"
    failures: list[str] = []
    for name in TYPE2_MIXED_CORRIDOR_COUNTEREXAMPLES:
        case = by_name[name]
        if case.applicable or case.formula != TYPE2_NOT_APPLICABLE:
            failures.append(_format_case(case))
        # Evidence: the unguarded formula still disagrees with the board.
        if case.unguarded_hunter == case.board_search:
            failures.append(
                f"{name}: unguarded Hunter now matches board search; "
                "the counterexample is no longer evidence of the boundary"
            )
    assert len(TYPE2_MIXED_CORRIDOR_COUNTEREXAMPLES) == 13
    assert not failures, "guard missed mixed-corridor counterexamples:\n\n" + "\n\n".join(
        failures
    )


def test_sampled_type2_boards_hunter_matches_board_seki_search():
    """Clean enclosed Type 2 boards agree. Mixed corridors fire the guard.

    A remaining disagreement on an applicable board is a real
    contradiction. Do not rewrite the Type 2 formula or the board
    detector to force a match.
    """
    cases = sample_type2_cases()
    assert len(cases) >= 12, f"sampler produced only {len(cases)} Type 2 boards"
    guarded = [case for case in cases if not case.applicable]
    applicable = [case for case in cases if case.applicable]
    contradictions = [case for case in applicable if case.hunter != case.board_search]
    if contradictions:
        details = "\n\n".join(_format_case(case) for case in contradictions)
        raise AssertionError(
            f"{len(contradictions)} Hunter type 2 / board-seki contradiction(s) "
            f"in {len(applicable)} applicable positions:\n\n{details}"
        )
    guarded_names = {case.name for case in guarded}
    missing = [
        name for name in TYPE2_MIXED_CORRIDOR_COUNTEREXAMPLES if name not in guarded_names
    ]
    assert not missing, f"guard did not fire on {missing}"
    enclosed = [
        case
        for case in applicable
        if case.name.startswith("enclosed_")
        or case.name in {"classic_two_liberty_seki", "enclosed_il2", "enclosed_il3"}
    ]
    assert enclosed, "no enclosed Type 2 boards remained applicable"
    assert all(case.agrees for case in enclosed)


def test_sampler_covers_equal_and_unequal_outside_counts():
    cases = sample_type2_cases()
    equal = [case for case in cases if case.black_outside == case.white_outside]
    unequal = [case for case in cases if case.black_outside != case.white_outside]
    with_outside = [
        case for case in cases if case.black_outside or case.white_outside
    ]
    assert equal, "sampler produced no equal-OL Type 2 boards"
    assert unequal, "sampler produced no unequal-OL Type 2 boards"
    assert with_outside, "sampler produced no Type 2 boards with outside liberties"
