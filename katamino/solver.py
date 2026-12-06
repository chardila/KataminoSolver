"""Katamino solver: fill an R x C board using each given pentomino exactly once.

Pure logic: no printing, no sleeping, no global state.
"""
from collections import Counter

import numpy as np

from .pieces import CELLS, PIECES, orientations


def board_shape(names, rows=5, cols=None):
    total = len(names) * CELLS
    if cols is None:
        if total % rows:
            raise ValueError(f"{total} cells do not fit in {rows} rows")
        cols = total // rows
    if rows * cols != total:
        raise ValueError(f"board {rows}x{cols} != {total} cells of {len(names)} pieces")
    return rows, cols


def _validate(names):
    unknown = [n for n in names if n not in PIECES]
    if unknown:
        raise ValueError(f"unknown pieces: {unknown}; valid: {sorted(PIECES)}")
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        raise ValueError(f"repeated pieces: {dup}")
    if not names:
        raise ValueError("no pieces given")


def _anchored(shape):
    """Orientations as cell offsets relative to their first (row-major) cell."""
    out = []
    for o in orientations(shape):
        cells = list(zip(*np.nonzero(o)))
        r0, c0 = cells[0]
        out.append([(r - r0, c - c0) for r, c in cells])
    return out


def _regions_ok(board):
    """False if any empty region has a size that is not a multiple of 5."""
    rows, cols = board.shape
    seen = np.zeros(board.shape, dtype=bool)
    for r in range(rows):
        for c in range(cols):
            if board[r, c] or seen[r, c]:
                continue
            size, stack = 0, [(r, c)]
            seen[r, c] = True
            while stack:
                y, x = stack.pop()
                size += 1
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and not board[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        stack.append((ny, nx))
            if size % CELLS:
                return False
    return True


def iter_solutions(names, rows=5, cols=None):
    """Yield every tiling as an int grid; cell value = 1-based index in `names`."""
    names = list(names)
    _validate(names)
    rows, cols = board_shape(names, rows, cols)
    variants = [_anchored(PIECES[n]) for n in names]
    board = np.zeros((rows, cols), dtype=int)
    used = [False] * len(names)

    def rec(placed):
        if placed == len(names):
            yield board.copy()
            return
        empty = np.argwhere(board == 0)[0]  # first empty cell, row-major
        r, c = int(empty[0]), int(empty[1])
        for i, offsets_list in enumerate(variants):
            if used[i]:
                continue
            for offsets in offsets_list:
                cells = [(r + dr, c + dc) for dr, dc in offsets]
                if all(0 <= y < rows and 0 <= x < cols and not board[y, x] for y, x in cells):
                    for y, x in cells:
                        board[y, x] = i + 1
                    used[i] = True
                    if _regions_ok(board):
                        yield from rec(placed + 1)
                    used[i] = False
                    for y, x in cells:
                        board[y, x] = 0

    yield from rec(0)


def canonical(grid):
    """Representative of a solution under the board's symmetries (flips, 180° turn)."""
    variants = [grid, np.flipud(grid), np.fliplr(grid), np.rot90(grid, 2)]
    if grid.shape[0] == grid.shape[1]:
        variants += [grid.T, np.rot90(grid, 1), np.rot90(grid, 3), np.rot90(grid.T, 2)]
    return min(variants, key=lambda g: g.tobytes())


def solve(names, rows=5, cols=None, first_only=False, unique=False):
    """Return a list of solutions. `unique` drops symmetric duplicates."""
    out, seen = [], set()
    for g in iter_solutions(names, rows, cols):
        if unique:
            key = canonical(g).tobytes()
            if key in seen:
                continue
            seen.add(key)
        out.append(g)
        if first_only:
            break
    return out
