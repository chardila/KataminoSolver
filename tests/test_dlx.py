from katamino.dlx import DLX


def solve_all(n_cols, rows):
    d = DLX(n_cols)
    for i, cols in enumerate(rows):
        d.add_row(i, cols)
    return sorted(sorted(s) for s in d.solutions())


def test_knuth_example():
    # Knuth, "Dancing Links": the unique cover is rows B, D, F
    rows = [[2, 4, 5], [0, 3, 6], [1, 2, 5], [0, 3], [1, 6], [3, 4, 6]]
    assert solve_all(7, rows) == [[0, 3, 4]]


def test_no_solution():
    assert solve_all(3, [[0, 1], [1, 2]]) == []


def test_multiple_solutions():
    assert solve_all(2, [[0], [1], [0, 1]]) == [[0, 1], [2]]


def test_empty_matrix_has_one_empty_solution():
    assert solve_all(0, []) == [[]]
