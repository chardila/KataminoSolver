import argparse
import sys

from .pieces import PIECES
from .render import animate, render
from .solver import iter_solutions, canonical


def main(argv=None):
    p = argparse.ArgumentParser(prog="katamino", description="Solve a Katamino puzzle.")
    p.add_argument("pieces", help="piece letters, e.g. LYTP (from %s)" % "".join(PIECES))
    p.add_argument("--rows", type=int, default=5, help="board height (default 5)")
    p.add_argument("--cols", type=int, help="board width (default: pieces*5/rows)")
    p.add_argument("--first", action="store_true", help="stop at the first solution")
    p.add_argument("--unique", action="store_true", help="skip solutions equal under board symmetry")
    p.add_argument("--count", action="store_true", help="only print the number of solutions")
    p.add_argument("--color", action="store_true", help="ANSI colors")
    p.add_argument("--animate", action="store_true",
                   help="draw each solution piece by piece (terminal only)")
    p.add_argument("--delay", type=float, default=0.4,
                   help="seconds between frames with --animate (default 0.4)")
    a = p.parse_args(argv)

    names = list(a.pieces.upper())
    seen, n = set(), 0
    try:
        for g in iter_solutions(names, a.rows, a.cols, break_symmetry=a.unique):
            if a.unique:
                key = canonical(g).tobytes()
                if key in seen:
                    continue
                seen.add(key)
            n += 1
            if a.animate and not a.count:
                animate(g, names, a.delay, a.color)
                print()
            elif not a.count:
                print(render(g, names, a.color), end="\n\n")
            if a.first:
                break
    except ValueError as e:
        p.error(str(e))
    print(f"{n} solution(s)", file=sys.stderr if not a.count else sys.stdout)
    return 0 if n else 1


if __name__ == "__main__":
    sys.exit(main())
