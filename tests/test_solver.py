import numpy as np
import pytest

from katamino import canonical, solve
from katamino.__main__ import main
from katamino.pieces import PIECES
from katamino.solver import board_shape

# (pieces, all solutions, solutions up to board symmetry), cross-checked
# against an independent brute-force enumerator.
KNOWN = [
    ("LYT", 4, 1),
    ("LYTP", 4, 1),
    ("LVP", 4, 1),
    ("LVPZ", 8, 2),
    ("NPU", 4, 1),
    ("YPUN", 4, 1),
    ("PUF", 4, 1),
    ("LNVZ", 8, 2),
    # 5 pieces -> square 5x5 board, so 8 symmetries apply (4 for the rest)
    ("LYTPW", 8, 1),
    ("NPULZ", 16, 2),
]


def assert_valid(grid, names):
    assert (grid > 0).all(), "board has holes"
    for i, name in enumerate(names, 1):
        cells = np.argwhere(grid == i)
        assert len(cells) == 5
        r, c = cells.min(axis=0)
        r2, c2 = cells.max(axis=0)
        mask = (grid[r:r2 + 1, c:c2 + 1] == i).astype(int)
        from katamino.pieces import orientations
        assert any(m.shape == mask.shape and (m == mask).all()
                   for m in orientations(PIECES[name])), f"{name} has wrong shape"


@pytest.mark.parametrize("pieces,total,classes", KNOWN)
def test_known_counts(pieces, total, classes):
    sols = solve(list(pieces))
    for g in sols:
        assert_valid(g, pieces)
    assert len({canonical(g).tobytes() for g in sols}) == classes
    if total is not None:
        assert len(sols) == total


def test_unique_and_first_only():
    assert len(solve(list("LVPZ"), unique=True)) == 2
    assert len(solve(list("LVPZ"), first_only=True)) == 1


def test_no_solution():
    assert solve(["X", "I"], rows=5) == []  # X and I cannot tile 5x2


def test_other_board_height():
    sols = solve(["I", "L", "N"], rows=3, cols=5)
    for g in sols:
        assert (g > 0).all()


def test_errors():
    with pytest.raises(ValueError):
        solve(["Q"])
    with pytest.raises(ValueError):
        solve(["L", "L"])
    with pytest.raises(ValueError):
        solve([])
    with pytest.raises(ValueError):
        board_shape(["L", "Y"], rows=5, cols=3)
    with pytest.raises(ValueError):
        board_shape(["L"], rows=3)


def test_cli(capsys):
    assert main(["LYTP", "--unique"]) == 0
    out = capsys.readouterr().out
    assert out.count("\n") >= 5 and "L" in out
    assert main(["XI"]) == 1
    assert main(["LVPZ", "--count", "--unique"]) == 0
    assert capsys.readouterr().out.strip() == "2 solution(s)"
    with pytest.raises(SystemExit):
        main(["LQ"])


def test_break_symmetry_loses_no_class():
    from katamino import iter_solutions
    for pieces in ("LVPZ", "LYTPW", "NPULZ", "YPUN"):
        full = {canonical(g).tobytes() for g in iter_solutions(list(pieces))}
        pruned = list(iter_solutions(list(pieces), break_symmetry=True))
        assert {canonical(g).tobytes() for g in pruned} == full
        assert len(pruned) <= len(list(iter_solutions(list(pieces))))


# Known pentomino tiling counts (all 12 pieces, up to symmetry); see e.g. Wikipedia.
ALL12 = list("FILNPTUVWXYZ")


def test_3x20_has_2_solutions():
    assert len(solve(ALL12, rows=3, unique=True)) == 2


@pytest.mark.slow
@pytest.mark.parametrize("rows,expected", [(4, 368), (5, 1010), (6, 2339)])
def test_full_pentomino_reference_counts(rows, expected):
    assert len(solve(ALL12, rows=rows, unique=True)) == expected
