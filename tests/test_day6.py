from io import StringIO

from aoc2026.days.day6 import Airfield


def test_day6():
    airfield = Airfield(StringIO("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"))
    # assert False
    assert airfield.find_centre() == 6
    assert airfield.find_new_coord(7, (11, 20), (10, 22), (12, 20)) == (12, 22)
