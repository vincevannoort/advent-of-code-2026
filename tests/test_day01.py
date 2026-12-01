import unittest
from pathlib import Path

from solutions.day01 import part_one, part_two

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "examples" / "01.txt"


class Day01ExampleTests(unittest.TestCase):
    def test_part_one(self):
        self.assertEqual(part_one(EXAMPLE.read_text(encoding="utf-8")), 186276)

    def test_part_two(self):
        self.assertEqual(part_two(EXAMPLE.read_text(encoding="utf-8")), 193050)
