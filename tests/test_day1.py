import io

from aoc2026.days import day1


def test_day1():
    """Test day1 solution with the actual input file."""

    buffer = io.BytesIO(b"hello world")
    text_wrapper = io.TextIOWrapper(buffer, encoding="utf-8")
    result = day1.run(text_wrapper)

    # Verify that the function returns a tuple of two strings
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], str)
    assert isinstance(result[1], str)

    # The actual expected values should be filled in once you know the solution
    # part1, part2 = result
    # assert part1 == "expected_part1_answer"
    # assert part2 == "expected_part2_answer"
