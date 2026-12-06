# KataminoSolver

Solves [Katamino](https://en.wikipedia.org/wiki/Katamino) puzzles: tile a 5×N board with N distinct pentominoes (rotations and reflections allowed).

```bash
pip install -e .          # or: pip install -r requirements.txt
python -m katamino LYTP              # all solutions for pieces L, Y, T, P (5x4 board)
python -m katamino LYTP --unique     # skip solutions equal under board symmetry
python -m katamino LYTPWZ --first    # stop at the first one
python -m katamino YPUNVF --count --unique
python -m katamino LYTP --unique --animate   # watch pieces being placed (--delay 0.4)
python -m katamino IXLN --rows 4     # other board height
python -m pytest tests -m 'not slow'   # needs pytest; drop -m for the full-pentomino reference checks
```

Pieces: `F I L N P T U V W X Y Z`. As a library: `from katamino import solve`.

## How it works

The puzzle is an exact-cover problem: one column per piece and one per board cell, one row per placement of a piece (every orientation, every position). `katamino/dlx.py` solves it with Knuth's Algorithm X using Dancing Links, always branching on the column with the fewest candidates.

`--unique` prunes symmetry inside the search: the first piece keeps one placement per orbit of the board's symmetry group, and remaining duplicates are collapsed by a canonical form. Results match the known pentomino tilings: 3×20 → 2, 4×15 → 368, 5×12 → 1010, 6×10 → 2339.
