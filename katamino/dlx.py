"""Exact cover via Knuth's Algorithm X with Dancing Links (DLX).

Every column is primary: a solution is a set of rows covering each column once.
"""


class DLX:
    def __init__(self, n_columns):
        n = n_columns
        # node 0 is the root, 1..n are column headers, then one node per 1 in the matrix
        self.L = list(range(-1, n))
        self.R = list(range(1, n + 2))
        self.L[0], self.R[n] = n, 0
        self.U = list(range(n + 1))
        self.D = list(range(n + 1))
        self.C = list(range(n + 1))   # column header of each node
        self.S = [0] * (n + 1)        # column sizes
        self.row = [-1] * (n + 1)     # row id of each node
        self.n = n

    def add_row(self, row_id, columns):
        """Add a row covering the given 0-based columns."""
        first = None
        for col in columns:
            c = col + 1
            node = len(self.C)
            self.C.append(c)
            self.row.append(row_id)
            self.U.append(self.U[c])
            self.D.append(c)
            self.D[self.U[c]] = node
            self.U[c] = node
            self.S[c] += 1
            if first is None:
                first = node
                self.L.append(node)
                self.R.append(node)
            else:
                last = self.L[first]
                self.L.append(last)
                self.R.append(first)
                self.R[last] = node
                self.L[first] = node
            self.S.append(0)

    def _cover(self, c):
        L, R, U, D, C, S = self.L, self.R, self.U, self.D, self.C, self.S
        R[L[c]], L[R[c]] = R[c], L[c]
        i = D[c]
        while i != c:
            j = R[i]
            while j != i:
                D[U[j]], U[D[j]] = D[j], U[j]
                S[C[j]] -= 1
                j = R[j]
            i = D[i]

    def _uncover(self, c):
        L, R, U, D, C, S = self.L, self.R, self.U, self.D, self.C, self.S
        i = U[c]
        while i != c:
            j = L[i]
            while j != i:
                S[C[j]] += 1
                D[U[j]], U[D[j]] = j, j
                j = L[j]
            i = U[i]
        R[L[c]], L[R[c]] = c, c

    def solutions(self):
        """Yield each solution as a list of row ids."""
        R, D, C, S, L = self.R, self.D, self.C, self.S, self.L
        chosen = []

        def search():
            if R[0] == 0:
                yield [self.row[n] for n in chosen]
                return
            # column with the fewest rows (S heuristic)
            c, best, j = R[0], S[R[0]], R[R[0]]
            while j != 0:
                if S[j] < best:
                    c, best = j, S[j]
                j = R[j]
            if best == 0:
                return
            self._cover(c)
            r = D[c]
            while r != c:
                chosen.append(r)
                j = R[r]
                while j != r:
                    self._cover(C[j])
                    j = R[j]
                yield from search()
                j = L[r]
                while j != r:
                    self._uncover(C[j])
                    j = L[j]
                chosen.pop()
                r = D[r]
            self._uncover(c)

        yield from search()
