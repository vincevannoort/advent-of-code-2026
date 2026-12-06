from pathlib import Path

from solutions.day06 import part_one, part_two
from utils.grid import Coordinate

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "examples" / "06.txt"


def test_part_one():
    assert part_one(EXAMPLE.read_text(encoding="utf-8")) == 6


def test_part_two():
    # In the above example, if you were to instead
    # place the light with ID 1 at 11,20,
    # place the light with ID 2 at 10,22, and
    # place the light with ID 3 at 12,20,
    # then the light with ID 7 would end up at coordinates 12,22.
    assert part_two(
        EXAMPLE.read_text(encoding="utf-8"),
        {
            1: Coordinate(47, 30),
            2: Coordinate(29, 59),
            3: Coordinate(56, 35),
        },
        7,
    ) == (12, 2)
