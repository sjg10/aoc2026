from io import StringIO

from aoc2026.days import day2


def test_day2_p1():
    result = day2.run(StringIO("obbvb"))
    assert result[0] == "16"
    result = day2.run(StringIO("roygbv"))
    assert result[0] == "11"
    result = day2.run(StringIO("vbgyor"))
    assert result[0] == "30"
    result = day2.run(StringIO("vvvvvv"))
    assert result[0] == "35"
    result = day2.run(StringIO("vbgyor"))
    assert result[0] == "30"


def test_day2_p2():
    result = day2.run(StringIO("vrvbvg"))
    assert result[1] == "33"
    result = day2.run(StringIO("groovyyoyo"))
    assert result[1] == "55"
    result = day2.run(StringIO("roygbvroygbvroygbv"))
    assert result[1] == "103"
