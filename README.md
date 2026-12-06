# KataminoSolver

Solves [Katamino](https://en.wikipedia.org/wiki/Katamino) puzzles: tile a 5×N board with N distinct pentominoes (rotations and reflections allowed).

## Installation

Requires Python 3.10+. Use a virtual environment so the dependencies (numpy) stay isolated from your system Python:

```bash
git clone https://github.com/chardila/KataminoSolver.git
cd KataminoSolver
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

On Windows, activate with `.venv\Scripts\activate` instead. Use `pip install -e .` if you do not need the tests (`[dev]` adds pytest).

Activate the environment (`source .venv/bin/activate`) in every new terminal before using `katamino`. To leave it, run `deactivate`. Without activating, you can call it directly: `.venv/bin/python -m katamino LYTP`.

## Usage

Pieces are given as letters, each used once: `F I L N P T U V W X Y Z`. The board has 5 rows and one column per piece.

```bash
katamino LYTP
katamino LYTP --unique
katamino LYTPWZ --first
katamino YPUNVF --count --unique
katamino LYTP --unique --animate
katamino LYTPWZ --first --animate --delay 0.8 --color
katamino IXLN --rows 4
```

| Option | Effect |
|---|---|
| `--unique` | skip solutions equal under board symmetry |
| `--first` | stop at the first solution |
| `--count` | print only the number of solutions |
| `--rows N` / `--cols N` | board size (default: 5 rows) |
| `--animate` / `--delay S` | draw each solution piece by piece (terminal only; default delay 0.4 s) |
| `--color` | ANSI colors |

`python -m katamino ...` is equivalent to `katamino ...`.

> Do not paste commands with a trailing `# comment` into zsh: in an interactive shell it passes `#` as an argument.

## Use as a library

```python
from katamino import solve, iter_solutions, canonical
from katamino.render import render

names = list("LYTP")
grids = solve(names, unique=True)
print(render(grids[0], names))
```

`solve(names, rows=5, cols=None, first_only=False, unique=False)` returns a list of NumPy grids; each cell holds the 1-based index in `names` of the piece covering it. `iter_solutions(names, rows, cols, break_symmetry=False)` yields them lazily, which is better for large boards. `canonical(grid)` returns the representative of a solution under the board's symmetries.

## Tests

```bash
pytest -m "not slow"
pytest
```

The first runs in about 2 s. The second adds reference checks over all 12 pentominoes (several minutes).

## How it works

The puzzle is an exact-cover problem: one column per piece and one per board cell, one row per placement of a piece (every orientation, every position). `katamino/dlx.py` solves it with Knuth's Algorithm X using Dancing Links, always branching on the column with the fewest candidates.

`--unique` prunes symmetry inside the search: the first piece keeps one placement per orbit of the board's symmetry group, and remaining duplicates are collapsed by a canonical form. Results match the known pentomino tilings: 3×20 → 2, 4×15 → 368, 5×12 → 1010, 6×10 → 2339.
