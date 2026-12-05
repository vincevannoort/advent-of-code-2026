from pathlib import Path

from solutions.day04 import part_one, part_two

EXAMPLE_PART_1 = Path(__file__).resolve().parents[1] / "data" / "examples" / "04.1.txt"
EXAMPLE_PART_2 = Path(__file__).resolve().parents[1] / "data" / "examples" / "04.2.txt"


def test_part_one():

    assert part_one("rgbrgbrgbr") == 3
    assert part_one("o??v???y") == 5
    assert part_one("??bg?v??") == 4
    assert part_one("??b?????") == 1
    assert part_one("???") == 1
    assert part_one("?g") == 1
    assert part_one("g?") == 1
    assert part_one("???b?") == 1
    assert part_one("?g?r?g?rrgr") == 4
    assert part_one(EXAMPLE_PART_1.read_text(encoding="utf-8")) == 16


def test_part_two():
    assert part_two(EXAMPLE_PART_2.read_text(encoding="utf-8")) == 16
