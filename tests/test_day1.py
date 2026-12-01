import io

from aoc2026.days import day1


def test_day1_p1():
    buffer = io.BytesIO(b"""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""")
    text_wrapper = io.TextIOWrapper(buffer, encoding="utf-8")
    result = day1.run(text_wrapper)

    # Verify that the function returns a tuple of two strings
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], str)
    assert result[0] == "186276"
    assert isinstance(result[1], str)
    assert result[1] == "193050"
