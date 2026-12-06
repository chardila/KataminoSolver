# KataminoSolver

Solves [Katamino](https://en.wikipedia.org/wiki/Katamino) puzzles: tile a 5×N board with N distinct pentominoes (rotations and reflections allowed).

```bash
pip install -r requirements.txt
python -m katamino LYTP              # all solutions for pieces L, Y, T, P (5x4 board)
python -m katamino LYTP --unique     # skip solutions equal under board symmetry
python -m katamino LYTPWZ --first    # stop at the first one
python -m katamino YPUNVF --count --unique
python -m katamino IXLN --rows 4     # other board height
python -m pytest tests               # needs pytest
```

Pieces: `F I L N P T U V W X Y Z`. As a library: `from katamino import solve`.

`KataminoSolver.py`, `KataminoSolver2.py`, `testing.py` and the JSON files are the legacy versions, kept for reference.
