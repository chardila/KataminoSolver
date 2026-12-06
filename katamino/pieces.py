"""The 12 pentominoes and their distinct orientations."""
import numpy as np

PIECES = {
    "L": [[1, 0], [1, 0], [1, 0], [1, 1]],
    "Y": [[0, 1], [1, 1], [0, 1], [0, 1]],
    "T": [[1, 1, 1], [0, 1, 0], [0, 1, 0]],
    "N": [[0, 1], [0, 1], [1, 1], [1, 0]],
    "P": [[1, 1], [1, 1], [1, 0]],
    "U": [[1, 0, 1], [1, 1, 1]],
    "V": [[1, 0, 0], [1, 0, 0], [1, 1, 1]],
    "F": [[0, 1, 1], [1, 1, 0], [0, 1, 0]],
    "Z": [[1, 1, 0], [0, 1, 0], [0, 1, 1]],
    "W": [[1, 0, 0], [1, 1, 0], [0, 1, 1]],
    "I": [[1, 1, 1, 1, 1]],
    "X": [[0, 1, 0], [1, 1, 1], [0, 1, 0]],
}
PIECES = {name: np.array(shape, dtype=int) for name, shape in PIECES.items()}
CELLS = 5


def orientations(shape):
    """Distinct rotations/reflections of a piece, as a list of arrays."""
    seen = {}
    for base in (shape, np.fliplr(shape)):
        for k in range(4):
            m = np.rot90(base, k)
            seen.setdefault((m.shape, m.tobytes()), m)
    return list(seen.values())
