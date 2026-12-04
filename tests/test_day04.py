from pathlib import Path

import pytest

from solutions.day04 import part_one, part_two

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "examples" / "04.txt"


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
    assert part_one(EXAMPLE.read_text(encoding="utf-8")) == 16


@pytest.mark.skip(reason="Replace with the example answer, then remove this decorator")
def test_part_two():
    assert part_two(EXAMPLE.read_text(encoding="utf-8")) == ...
