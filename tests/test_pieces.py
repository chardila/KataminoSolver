import pytest

from katamino.pieces import CELLS, PIECES, orientations

# number of distinct rotations/reflections of each free pentomino
EXPECTED = {"F": 8, "I": 2, "L": 8, "N": 8, "P": 8, "T": 4,
            "U": 4, "V": 4, "W": 4, "X": 1, "Y": 8, "Z": 4}


def test_twelve_pieces_of_five_cells():
    assert set(PIECES) == set(EXPECTED)
    assert all(p.sum() == CELLS for p in PIECES.values())


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_orientation_count(name):
    assert len(orientations(PIECES[name])) == EXPECTED[name]


def test_63_fixed_pentominoes():
    assert sum(EXPECTED.values()) == 63
