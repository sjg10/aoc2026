from io import StringIO

from aoc2026.days.day7 import volcano_solve

EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


def test_day7():
    res = volcano_solve(StringIO(EXAMPLE), ["SHOVEL"])
    assert res[0] == (10185, 13797)
