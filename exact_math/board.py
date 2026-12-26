"""Minimal Go board used by the eye classifier and seki detector."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Iterator

EMPTY = 0
BLACK = 1
WHITE = 2

OPPONENT = {BLACK: WHITE, WHITE: BLACK}
COLOR_NAME = {BLACK: "black", WHITE: "white", EMPTY: "empty"}

Point = tuple[int, int]


def neighbors(r: int, c: int, size: int) -> Iterator[Point]:
    if r > 0:
        yield r - 1, c
    if r + 1 < size:
        yield r + 1, c
    if c > 0:
        yield r, c - 1
    if c + 1 < size:
        yield r, c + 1


@dataclass(frozen=True)
class Board:
    size: int
    cells: tuple[int, ...]

    @classmethod
    def empty(cls, size: int) -> Board:
        return cls(size, (EMPTY,) * (size * size))

    @classmethod
    def from_ascii(cls, diagram: str) -> Board:
        rows = [row.rstrip() for row in diagram.strip("\n").splitlines()]
        rows = [row.replace(" ", "") for row in rows if row.strip()]
        size = len(rows)
        if any(len(row) != size for row in rows):
            raise ValueError("ASCII diagram must be square")
        mapping = {".": EMPTY, "+": EMPTY, "X": BLACK, "x": BLACK, "B": BLACK,
                   "O": WHITE, "o": WHITE, "W": WHITE}
        cells: list[int] = []
        for row in rows:
            for ch in row:
                if ch not in mapping:
                    raise ValueError(f"unknown diagram character {ch!r}")
                cells.append(mapping[ch])
        return cls(size, tuple(cells))

    def idx(self, r: int, c: int) -> int:
        return r * self.size + c

    def get(self, r: int, c: int) -> int:
        return self.cells[self.idx(r, c)]

    def with_cell(self, r: int, c: int, color: int) -> Board:
        cells = list(self.cells)
        cells[self.idx(r, c)] = color
        return Board(self.size, tuple(cells))

    def points(self) -> Iterator[Point]:
        for r in range(self.size):
            for c in range(self.size):
                yield r, c

    def group_and_liberties(self, r: int, c: int) -> tuple[frozenset[Point], frozenset[Point]]:
        color = self.get(r, c)
        if color == EMPTY:
            return frozenset(), frozenset()
        stack = [(r, c)]
        group: set[Point] = set()
        liberties: set[Point] = set()
        while stack:
            pr, pc = stack.pop()
            if (pr, pc) in group:
                continue
            group.add((pr, pc))
            for nr, nc in neighbors(pr, pc, self.size):
                value = self.get(nr, nc)
                if value == EMPTY:
                    liberties.add((nr, nc))
                elif value == color and (nr, nc) not in group:
                    stack.append((nr, nc))
        return frozenset(group), frozenset(liberties)

    def groups(self, color: int | None = None) -> list[tuple[frozenset[Point], frozenset[Point]]]:
        seen: set[Point] = set()
        found: list[tuple[frozenset[Point], frozenset[Point]]] = []
        for r, c in self.points():
            value = self.get(r, c)
            if value == EMPTY or (color is not None and value != color):
                continue
            if (r, c) in seen:
                continue
            group, liberties = self.group_and_liberties(r, c)
            seen.update(group)
            found.append((group, liberties))
        return found

    def play(self, r: int, c: int, color: int) -> Board | None:
        if not (0 <= r < self.size and 0 <= c < self.size):
            return None
        if self.get(r, c) != EMPTY:
            return None
        nxt = self.with_cell(r, c, color)
        captured: set[Point] = set()
        for nr, nc in neighbors(r, c, self.size):
            if nxt.get(nr, nc) == OPPONENT[color]:
                group, liberties = nxt.group_and_liberties(nr, nc)
                if not liberties:
                    captured.update(group)
        if captured:
            cells = list(nxt.cells)
            for cr, cc in captured:
                cells[nxt.idx(cr, cc)] = EMPTY
            nxt = Board(self.size, tuple(cells))
        _, own_liberties = nxt.group_and_liberties(r, c)
        if not own_liberties:
            return None
        return nxt

    def legal_moves(self, color: int) -> list[Point]:
        moves: list[Point] = []
        for r, c in self.points():
            if self.get(r, c) == EMPTY and self.play(r, c, color) is not None:
                moves.append((r, c))
        return moves

    def ascii(self) -> str:
        glyphs = {EMPTY: ".", BLACK: "X", WHITE: "O"}
        rows = []
        for r in range(self.size):
            rows.append("".join(glyphs[self.get(r, c)] for c in range(self.size)))
        return "\n".join(rows)

    def key(self) -> tuple[int, ...]:
        return self.cells


def empty_region(board: Board, start: Point) -> frozenset[Point]:
    if board.get(*start) != EMPTY:
        return frozenset()
    stack = [start]
    region: set[Point] = set()
    while stack:
        r, c = stack.pop()
        if (r, c) in region:
            continue
        if board.get(r, c) != EMPTY:
            continue
        region.add((r, c))
        stack.extend(neighbors(r, c, board.size))
    return frozenset(region)


def surrounding_colors(board: Board, region: Iterable[Point]) -> set[int]:
    colors: set[int] = set()
    region_set = set(region)
    for r, c in region_set:
        for nr, nc in neighbors(r, c, board.size):
            if (nr, nc) not in region_set:
                colors.add(board.get(nr, nc))
    return colors
