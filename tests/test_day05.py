from pathlib import Path

import pytest

from solutions.day05 import part_one, part_two, press_buttons

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "examples" / "05.txt"


def test_part_one():
    assert press_buttons((None, None, None)) == 0
    assert press_buttons(("[9]", "[oct]", "[bksp]")) == 1
    assert press_buttons(("[9]", "[/2]", "[/2]")) == 2
    assert press_buttons(("[9]", "[/2]", None)) == 4
    assert press_buttons(("[9]", "[oct]", "[/2]")) == 5
    assert press_buttons(("[9]", "[*9]", "[bksp]")) == 8
    assert press_buttons(("[9]", None, None)) == 9
    assert press_buttons(("[9]", "[oct]", None)) == 11
    assert press_buttons(("[9]", "[oct]", "[oct]")) == 13
    assert press_buttons(("[9]", "[bksp]", None)) == 0
    assert press_buttons(("[9]", "[/2]", "[*9]")) == 36
    assert press_buttons(("[9]", "[*9]", "[/2]")) == 40
    assert press_buttons(("[9]", "[9]", "[/2]")) == 49
    assert press_buttons(("[9]", "[*9]", None)) == 81
    assert press_buttons(("[9]", "[*9]", "[1->9]")) == 89
    assert press_buttons(("[9]", "[9]", None)) == 99
    assert press_buttons(("[9]", "[oct]", "[9]")) == 119
    assert press_buttons(("[9]", "[*9]", "[oct]")) == 121
    assert press_buttons(("[9]", "[9]", "[oct]")) == 143
    assert press_buttons(("[9]", "[*9]", "[*9]")) == 729
    assert press_buttons(("[9]", "[*9]", "[9]")) == 819
    assert press_buttons(("[9]", "[9]", "[*9]")) == 891
    assert press_buttons(("[9]", "[9]", "[9]")) == 999
    assert part_one(EXAMPLE.read_text(encoding="utf-8")) == 4268


@pytest.mark.skip(reason="Replace with the example answer, then remove this decorator")
def test_part_two():
    assert part_two(EXAMPLE.read_text(encoding="utf-8")) == ...
