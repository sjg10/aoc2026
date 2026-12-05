from io import StringIO

from aoc2026.days.day5 import run


def test_day5():
    res = run(StringIO("[9] [*9] [/2] [1->9] [oct] [bksp]"))
    assert res[0] == "4268"
    assert res[1] == "35332647"
