"""Katamino solver: fill an R x C board using each given pentomino exactly once.

Pure logic: no printing, no sleeping, no global state.
"""
from collections import Counter

import numpy as np

from .dlx import DLX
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


def _symmetries(rows, cols):
    """Board symmetries as cell maps (r, c) -> (r', c'); includes the identity."""
    syms = [lambda r, c: (r, c),
            lambda r, c: (rows - 1 - r, c),
            lambda r, c: (r, cols - 1 - c),
            lambda r, c: (rows - 1 - r, cols - 1 - c)]
    if rows == cols:
        syms += [lambda r, c: (c, r),
                 lambda r, c: (c, rows - 1 - r),
                 lambda r, c: (rows - 1 - c, r),
                 lambda r, c: (rows - 1 - c, rows - 1 - r)]
    return syms


def _placements(shape, rows, cols):
    """Every position of every orientation of a piece, as sorted tuples of flat cells."""
    out = set()
    for o in orientations(shape):
        cells = list(zip(*np.nonzero(o)))
        for r in range(rows - o.shape[0] + 1):
            for c in range(cols - o.shape[1] + 1):
                out.add(tuple(sorted((r + y) * cols + c + x for y, x in cells)))
    return sorted(out)


def iter_solutions(names, rows=5, cols=None, break_symmetry=False):
    """Yield every tiling as an int grid; cell value = 1-based index in `names`.

    With `break_symmetry`, the first piece is restricted to one placement per
    orbit of the board's symmetry group. Every solution then has at least one
    symmetric image yielded, so no class of solutions is lost (some classes can
    still appear more than once; use `canonical` to collapse them).
    """
    names = list(names)
    _validate(names)
    rows, cols = board_shape(names, rows, cols)
    n = len(names)
    syms = _symmetries(rows, cols)

    dlx = DLX(n + rows * cols)  # columns: one per piece, then one per cell
    rows_index = []             # row id -> (piece index, cells)
    for i, name in enumerate(names):
        for cells in _placements(PIECES[name], rows, cols):
            if break_symmetry and i == 0:
                images = (tuple(sorted(
                    (lambda rc: rc[0] * cols + rc[1])(f(*divmod(x, cols))) for x in cells))
                    for f in syms)
                if cells != min(images):
                    continue
            dlx.add_row(len(rows_index), [i] + [n + x for x in cells])
            rows_index.append((i, cells))

    for sol in dlx.solutions():
        grid = np.zeros(rows * cols, dtype=int)
        for rid in sol:
            i, cells = rows_index[rid]
            grid[list(cells)] = i + 1
        yield grid.reshape(rows, cols)


def canonical(grid):
    """Representative of a solution under the board's symmetries (flips, 180° turn)."""
    variants = [grid, np.flipud(grid), np.fliplr(grid), np.rot90(grid, 2)]
    if grid.shape[0] == grid.shape[1]:
        variants += [grid.T, np.rot90(grid, 1), np.rot90(grid, 3), np.rot90(grid.T, 2)]
    return min(variants, key=lambda g: g.tobytes())


def solve(names, rows=5, cols=None, first_only=False, unique=False):
    """Return a list of solutions. `unique` drops symmetric duplicates."""
    out, seen = [], set()
    for g in iter_solutions(names, rows, cols, break_symmetry=unique):
        if unique:
            key = canonical(g).tobytes()
            if key in seen:
                continue
            seen.add(key)
        out.append(g)
        if first_only:
            break
    return out
