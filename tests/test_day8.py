from io import StringIO

from aoc2026.days.day8 import run


def test_day8():
    res = run(StringIO("Seed: abcde\nPassword start: 60\nPassword length: 8"))
    assert res[0] == "dceacbed"
    assert res[1] == "edebcaac"
