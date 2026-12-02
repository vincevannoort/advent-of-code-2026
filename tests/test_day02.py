import unittest
from pathlib import Path

from solutions.day02 import part_one, part_two

EXAMPLE = Path(__file__).resolve().parents[1] / "data" / "examples" / "02.txt"


class Day02ExampleTests(unittest.TestCase):
    def test_part_one(self):
        self.assertEqual(part_one("o"), 1)
        self.assertEqual(part_one("y"), 2)
        self.assertEqual(part_one("g"), 3)
        self.assertEqual(part_one("b"), 4)
        self.assertEqual(part_one("v"), 5)
        self.assertEqual(part_one("r"), 6)
        self.assertEqual(part_one("roygbv"), 11)
        self.assertEqual(part_one("vbgyor"), 30)
        self.assertEqual(part_one("vvvvvv"), 35)

    def test_part_two(self):
        self.assertEqual(part_two("rybryb"), 32)
        self.assertEqual(part_two("vrvbvg"), 33)
        self.assertEqual(part_two("groovyyoyo"), 55)
        self.assertEqual(part_two("roygbvroygbvroygbv"), 103)
