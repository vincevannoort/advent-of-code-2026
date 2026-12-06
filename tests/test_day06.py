from pathlib import Path

import pytest

from solutions.day06 import part_one, part_two

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "examples" / "06.txt"


def test_part_one():
    assert part_one(EXAMPLE.read_text(encoding="utf-8")) == 6


@pytest.mark.skip(reason="Replace with the example answer, then remove this decorator")
def test_part_two():
    assert part_two(EXAMPLE.read_text(encoding="utf-8")) == ...
