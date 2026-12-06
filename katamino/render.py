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
