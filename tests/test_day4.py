from io import StringIO

from aoc2026.days.day4 import Barcode, run


def test_day4_p1():
    assert Barcode("rgbrgbrgbr").find_min_instruction_set() == 3
    assert Barcode("?rv").find_min_instruction_set() == 2
    assert Barcode("o??v???y").find_min_instruction_set() == 5
    assert Barcode("??bg?v??").find_min_instruction_set() == 4
    assert Barcode("??b?????").find_min_instruction_set() == 1
    assert Barcode("???").find_min_instruction_set() == 1


def test_day4_p2():
    res = run(
        StringIO(
            "rro??\n"
            "?g\n"
            "?g???\n"
            "??r?????\n"
            "??g?\n"
            "??\n"
            "yy?v?o\n"
            "???v\n"
            "b?g??\n"
            "?y??v?or\n"
            "????r?o\n"
            "??\n"
            "?????\n"
            "?r??v?r\n"
        )
    )
    assert res[1] == "16"
