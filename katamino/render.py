"""Text rendering of solved boards."""
import numpy as np

_COLORS = [91, 92, 93, 94, 95, 96, 97]


def render(grid, names=None, color=False):
    """Draw the board; each piece shows its letter (or number) in `names` order."""
    lines = []
    for row in grid:
        cells = []
        for v in row:
            if v == 0:
                cells.append(".")
                continue
            label = names[v - 1] if names else str(v)
            cells.append(f"\033[{_COLORS[(v - 1) % len(_COLORS)]}m{label}\033[0m" if color else label)
        lines.append(" ".join(cells))
    return "\n".join(lines)


def frames(grid, names=None, color=False):
    """Yield one rendering per piece placed, in piece order; the last is the full board."""
    for k in range(1, int(grid.max()) + 1):
        yield render(np.where(grid <= k, grid, 0), names, color)


def animate(grid, names=None, delay=0.4, color=False, out=None, sleep=None):
    """Draw a solution piece by piece, redrawing in place on a terminal.

    On a non-terminal stream only the final board is written (no delay).
    """
    import sys
    import time

    out = out or sys.stdout
    sleep = sleep or time.sleep
    if not out.isatty():
        out.write(render(grid, names, color) + "\n")
        return
    height = grid.shape[0]
    for i, frame in enumerate(frames(grid, names, color)):
        if i:
            out.write(f"\033[{height}A")  # cursor back to the top of the board
        out.write(frame + "\n")
        out.flush()
        sleep(delay)
