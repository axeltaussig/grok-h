"""Compose Worker E's board extractor with Worker G's corner classifier.

Round 3 Worker I: take the Sensei's Library corner diagrams named in
GROK_SL_FINDINGS.md, extract liberty counts from the board, feed those
counts into the corner eye-shape classifier, and check the combined
status against the SL pages.

Pipeline under test:
  Board.from_ascii
  -> extract_race_liberties (exact_math.board_liberties)
  -> defender eyespace points + location + outside liberties
  -> classify_points (exact_math.eyes)

Diagrams are the starting positions from the 2009 SL snapshot SGFs,
padded to a square ASCII board. Black owns the corner eyespace.
"""

from __future__ import annotations

from dataclasses import dataclass

import pytest

from exact_math.board import BLACK, WHITE, Board
from exact_math.board_liberties import extract_race_liberties
from exact_math.eyes import classify_points, infer_location


def _square(diagram: str) -> str:
    rows = [row.replace(" ", "") for row in diagram.strip().splitlines() if row.strip()]
    size = max(len(rows), max(len(row) for row in rows))
    padded = [row + "." * (size - len(row)) for row in rows]
    while len(padded) < size:
        padded.append("." * size)
    return "\n".join(padded)


def _seed(board: Board, color: int) -> tuple[int, int]:
    for point in board.points():
        if board.get(*point) == color:
            return point
    raise AssertionError(f"no stone of colour {color} on the board")


# RectangularSixInTheCorner, SGF starting diagrams.
# 0 OL: White fills every liberty outside the six-point corner eye.
RECT6_0_OL = _square(
    """
..XO
..XO
..XO
XXXO
OOOO
"""
)
# 1 OL: the first-line liberty at the right of the top Black stone.
RECT6_1_OL = _square(
    """
..X...
..XO.O
..XO..
XXXO..
OOOO..
"""
)
# ≥2 OL: first-line liberty plus the liberty under the left Black stone.
RECT6_2_OL = _square(
    """
..X...
..XO.O
..XO..
XXXO..
.OOO..
......
.O....
"""
)

# RectangularEightInTheCorner starting diagrams.
RECT8_0_OL = _square(
    """
..XO
..XO
..XO
..XO
XXXO
OOO.
"""
)
RECT8_1_OL = _square(
    """
..X...
..XO.O
..XO..
..XO..
XXXO..
OOO...
"""
)

# SquareNineInTheCorner starting diagrams (0 OL page diagram;
# 1 OL and ≥2 OL are the pre-move boards of those sections).
SQ9_0_OL = _square(
    """
...XO
...XO
...XO
XXXXO
OOOOO
"""
)
SQ9_1_OL = _square(
    """
...XO
...XO
...XO
XXXXO
.OOOO
.....
.O...
"""
)
SQ9_2_OL = _square(
    """
...X...
...XO.O
...XO..
XXXXO..
.OOOO..
.......
.O.....
"""
)


@dataclass(frozen=True)
class CornerCase:
    name: str
    diagram: str
    sl_outside: int
    shape: str
    size: int
    status: str
    local_result: str
    empty: frozenset[tuple[int, int]]


CASES = (
    CornerCase(
        name="rectangular six in the corner, 0 OL",
        diagram=RECT6_0_OL,
        sl_outside=0,
        shape="rectangular six",
        size=6,
        status="dead",
        local_result="dead if attacker first",
        empty=frozenset((r, c) for r in range(3) for c in range(2)),
    ),
    CornerCase(
        name="rectangular six in the corner, 1 OL",
        diagram=RECT6_1_OL,
        sl_outside=1,
        shape="rectangular six",
        size=6,
        status="unsettled",
        local_result="ko",
        empty=frozenset((r, c) for r in range(3) for c in range(2)),
    ),
    CornerCase(
        name="rectangular six in the corner, ≥2 OL",
        diagram=RECT6_2_OL,
        sl_outside=2,
        shape="rectangular six",
        size=6,
        status="alive",
        local_result="alive",
        empty=frozenset((r, c) for r in range(3) for c in range(2)),
    ),
    CornerCase(
        name="rectangular eight in the corner, 0 OL",
        diagram=RECT8_0_OL,
        sl_outside=0,
        shape="rectangular eight",
        size=8,
        status="unsettled",
        local_result="hyperactive; sente seki or 10,000-year ko",
        empty=frozenset((r, c) for r in range(4) for c in range(2)),
    ),
    CornerCase(
        name="rectangular eight in the corner, ≥1 OL",
        diagram=RECT8_1_OL,
        sl_outside=1,
        shape="rectangular eight",
        size=8,
        status="alive",
        local_result="alive with 7 points",
        empty=frozenset((r, c) for r in range(4) for c in range(2)),
    ),
    CornerCase(
        name="square nine in the corner, 0 OL",
        diagram=SQ9_0_OL,
        sl_outside=0,
        shape="square nine",
        size=9,
        status="unsettled",
        local_result="sente seki; tenuki dies to bulky five",
        empty=frozenset((r, c) for r in range(3) for c in range(3)),
    ),
    CornerCase(
        name="square nine in the corner, 1 OL",
        diagram=SQ9_1_OL,
        sl_outside=1,
        shape="square nine",
        size=9,
        status="unsettled",
        local_result="gote seki",
        empty=frozenset((r, c) for r in range(3) for c in range(3)),
    ),
    CornerCase(
        name="square nine in the corner, ≥2 OL",
        diagram=SQ9_2_OL,
        sl_outside=2,
        shape="square nine",
        size=9,
        status="alive",
        local_result="alive; seki attempt fails",
        empty=frozenset((r, c) for r in range(3) for c in range(3)),
    ),
)


def _pipeline(case: CornerCase):
    board = Board.from_ascii(case.diagram)
    race = extract_race_liberties(board, _seed(board, BLACK), _seed(board, WHITE))
    return board, race


@pytest.mark.parametrize("case", CASES, ids=[case.name for case in CASES])
def test_sl_corner_diagram_is_the_named_corner_eyespace(case: CornerCase):
    """The ASCII boards really are the SL corner shapes, independent of extraction."""
    board = Board.from_ascii(case.diagram)
    for point in case.empty:
        assert board.get(*point) == 0, f"{case.name}: {point} is not empty"
    assert infer_location(case.empty, board.size) == "corner"
    classified = classify_points(
        case.empty, location="corner", outside_liberties=case.sl_outside
    )
    assert classified.name == case.shape
    assert classified.size == case.size
    assert classified.status == case.status
    assert classified.local_result == case.local_result


@pytest.mark.parametrize("case", CASES, ids=[case.name for case in CASES])
def test_extractor_finds_the_corner_eyespace(case: CornerCase):
    board, race = _pipeline(case)
    spaces = race.black.eyespaces
    assert spaces, (
        f"{case.name}: extractor found no Black eyespace.\n"
        f"{board.ascii()}\n"
        f"OL={race.black.outside} EL={race.black.eye_liberties} "
        f"eye_size={race.black.eye_size} physical={race.black.physical_liberties} "
        f"outside_points={sorted(race.black.outside_points)} "
        f"eye_points={sorted(race.black.eye_points)} "
        f"shared={sorted(race.shared_points)}"
    )
    space = spaces[0]
    assert space.location == "corner"
    assert space.shape == case.shape
    assert space.size == case.size
    assert frozenset(space.empty) == case.empty
    assert race.black.eye_points == case.empty


@pytest.mark.parametrize("case", CASES, ids=[case.name for case in CASES])
def test_extracted_outside_liberties_match_sl_count(case: CornerCase):
    """Worker G's classifier keys off outside_liberties; those must be the SL count."""
    board, race = _pipeline(case)
    assert race.black.outside == case.sl_outside, (
        f"{case.name}: extractor OL={race.black.outside}, SL OL={case.sl_outside}.\n"
        f"{board.ascii()}\n"
        f"outside_points={sorted(race.black.outside_points)} "
        f"shared={sorted(race.shared_points)} "
        f"eye_points={sorted(race.black.eye_points)} "
        f"physical={race.black.physical_liberties}"
    )


@pytest.mark.parametrize("case", CASES, ids=[case.name for case in CASES])
def test_combined_pipeline_matches_sl_corner_status(case: CornerCase):
    """Extract from the board, classify with those counts, match SL status."""
    board, race = _pipeline(case)
    assert race.black.eyespaces, (
        f"{case.name}: cannot classify; extractor found no eyespace.\n"
        f"{board.ascii()}\n"
        f"OL={race.black.outside} EL={race.black.eye_liberties} "
        f"eye_size={race.black.eye_size} shared={race.shared}"
    )
    space = race.black.eyespaces[0]
    classified = classify_points(
        space.empty,
        location=space.location,
        outside_liberties=race.black.outside,
    )
    assert classified.name == case.shape
    assert classified.location == "corner"
    assert classified.status == case.status, (
        f"{case.name}: pipeline status={classified.status!r} "
        f"local={classified.local_result!r}; "
        f"SL status={case.status!r} local={case.local_result!r}. "
        f"Fed location={space.location!r} OL={race.black.outside} "
        f"shared={race.shared} empty={sorted(space.empty)}"
    )
    assert classified.local_result == case.local_result
