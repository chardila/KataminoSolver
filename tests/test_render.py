import io

import numpy as np

from katamino import solve
from katamino.__main__ import main
from katamino.render import animate, frames, render


def grid():
    return solve(list("LYTP"), first_only=True)[0]


def test_frames_add_one_piece_each():
    g, names = grid(), list("LYTP")
    fs = list(frames(g, names))
    assert len(fs) == 4
    assert [sum(ch.isalpha() for ch in f) for f in fs] == [5, 10, 15, 20]
    assert fs[-1] == render(g, names)


class FakeTTY(io.StringIO):
    def isatty(self):
        return True


def test_animate_tty_redraws_in_place():
    g, slept = grid(), []
    out = FakeTTY()
    animate(g, list("LYTP"), delay=0.1, out=out, sleep=slept.append)
    assert slept == [0.1] * 4
    assert out.getvalue().count(f"\033[{g.shape[0]}A") == 3
    assert out.getvalue().rstrip().endswith(render(g, list("LYTP")).splitlines()[-1])


def test_animate_non_tty_prints_final_board_only():
    out, slept = io.StringIO(), []
    animate(grid(), list("LYTP"), out=out, sleep=slept.append)
    assert slept == [] and out.getvalue() == render(grid(), list("LYTP")) + "\n"


def test_cli_animate_not_a_tty(capsys):
    assert main(["LYTP", "--unique", "--animate", "--delay", "0"]) == 0
    out = capsys.readouterr().out
    assert "\033[" not in out and out.count("L") >= 5
