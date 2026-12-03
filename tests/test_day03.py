from pathlib import Path

from solutions.day03 import part_one, part_two

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.txt"
EXAMPLE_ROTATED_1 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.1.txt"
EXAMPLE_ROTATED_2 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.2.txt"
EXAMPLE_ROTATED_3 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.3.txt"
EXAMPLE_ROTATED_4 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.4.txt"
EXAMPLE_ROTATED_5 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.5.txt"
EXAMPLE_ROTATED_6 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.6.txt"
EXAMPLE_ROTATED_7 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.7.txt"
EXAMPLE_ROTATED_8 = Path(__file__).resolve().parents[1] / "data" / "examples" / "03.8.txt"


def test_part_one():
    assert part_one(EXAMPLE.read_text(encoding="utf-8")) == 5


def test_part_two():
    assert part_two(EXAMPLE_ROTATED_1.read_text(encoding="utf-8")) == 1
    assert part_two(EXAMPLE_ROTATED_2.read_text(encoding="utf-8")) == 1
    assert part_two(EXAMPLE_ROTATED_3.read_text(encoding="utf-8")) == 1
    assert part_two(EXAMPLE_ROTATED_4.read_text(encoding="utf-8")) == 1
    assert part_two(EXAMPLE_ROTATED_5.read_text(encoding="utf-8")) == 6
    assert part_two(EXAMPLE_ROTATED_6.read_text(encoding="utf-8")) == 6
    assert part_two(EXAMPLE_ROTATED_7.read_text(encoding="utf-8")) == 5
    assert part_two(EXAMPLE_ROTATED_8.read_text(encoding="utf-8")) == 196
