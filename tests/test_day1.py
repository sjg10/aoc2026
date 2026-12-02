from io import StringIO

from aoc2026.days import day1


def test_day1():
    fs = StringIO(
        "57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76"
    )
    result = day1.run(fs)

    # Verify that the function returns a tuple of two strings
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], str)
    assert result[0] == "186276"
    assert isinstance(result[1], str)
    assert result[1] == "193050"
