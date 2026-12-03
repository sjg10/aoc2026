from io import StringIO

from aoc2026.days import day3


def test_day3_p1():
    result = day3.run(
        StringIO("""#...#
.....
.....
.....
#...#""")
    )
    assert result[0] == "1"

    result = day3.run(
        StringIO(""".#..#
.....
.....
.#..#
.....""")
    )
    assert result[0] == "1"

    result = day3.run(
        StringIO(""".....
.....
.##..
.##..
.....""")
    )
    assert result[0] == "1"

    result = day3.run(
        StringIO("""#.###
.##.#
##.##
.#.#.
.##.#""")
    )
    assert result[0] == "1"
    result = day3.run(
        StringIO("""#..#
.##.
.##.
#..#""")
    )
    assert result[0] == "2"

    result = day3.run(
        StringIO("""#...#
.....
..#.#
.....
#.#.#""")
    )
    assert result[0] == "2"

    result = day3.run(
        StringIO("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""")
    )
    assert result[0] == "2"

    result = day3.run(
        StringIO(""".##..
.##.#
.....
#.##.
..##.""")
    )
    assert result[0] == "2"

    result = day3.run(
        StringIO("""#.#.#
.....
#.#.#
.....
#.#.#""")
    )
    assert result[0] == "5"

    result = day3.run(
        StringIO("""#####
#####
#####
#####
#####""")
    )
    assert result[0] == "30"


def test_day3_p2():
    result = day3.run(
        StringIO("""#...#
.....
.....
.....
#...#""")
    )
    assert result[1] == "1"

    result = day3.run(
        StringIO(""".#...
....#
.....
#....
...#.""")
    )
    assert result[1] == "1"

    result = day3.run(
        StringIO("""..#..
.....
#...#
.....
..#..""")
    )
    assert result[1] == "1"

    result = day3.run(
        StringIO("""....#..
.......
#......
.......
......#
.......
..#....""")
    )
    assert result[1] == "1"

    # These maps each contain 6 squares (four small squares, a medium square, and a large square):

    result = day3.run(
        StringIO("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""")
    )
    assert result[1] == "6"

    result = day3.run(
        StringIO("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""")
    )
    assert result[1] == "6"

    # This map contains 5 squares:

    result = day3.run(
        StringIO("""#.###
.##.#
##.##
.#.#.
.##.#""")
    )
    assert result[1] == "5"

    # This map contains 196 squares:

    result = day3.run(
        StringIO("""#######
#######
#######
#######
#######
#######
#######""")
    )
    assert result[1] == "196"
