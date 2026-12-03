from collections.abc import Generator
from typing import NamedTuple

from termcolor import colored


class Coordinate(NamedTuple):
    x: int
    y: int


class Grid:
    def __init__(self, input_text: str) -> None:
        self.input_text = input_text
        self.grid = {}
        for y, line in enumerate(input_text.splitlines()):
            for x, char in enumerate(line):
                self.grid[(x, y)] = char

        # TODO: clean this up later
        # pyrefly: ignore[unbound-name]
        self.width = x + 1
        self.height = y + 1
        self.marker = "#"

    def __str__(self) -> str:
        return "\n".join(["".join([self.grid[(x, y)] for x in range(self.width)]) for y in range(self.height)])

    def highlight(self, coordinates: list[Coordinate], color: str = "green") -> None:
        print("\n")
        print(
            "\n".join(
                [
                    "".join(
                        [
                            colored(self.grid[(x, y)], color) if (x, y) in coordinates else self.grid[(x, y)]
                            for x in range(self.width)
                        ]
                    )
                    for y in range(self.height)
                ]
            ),
        )

    def __iter__(self) -> Generator[tuple[Coordinate, str]]:
        for y in range(self.height):
            for x in range(self.width):
                value = self.grid[(x, y)]
                if value == self.marker:
                    yield Coordinate(x, y), value

    def iter_partial(
        self,
        min_x: int = 0,
        min_y: int = 0,
    ) -> Generator[tuple[Coordinate, str]]:
        for x in range(min_x, self.width):
            for y in range(min_y, self.height):
                value = self.grid[(x, y)]
                if value == self.marker:
                    yield Coordinate(x, y), value


# TODO: very slow, but works, can probably come up with a much faster algorithm
def part_one(input_text: str) -> object:
    grid = Grid(input_text)
    squares = 0
    for top_left, value in grid:
        for top_right, value in grid:
            if not (top_left.y == top_right.y and top_left.x < top_right.x and top_left != top_right):
                continue
            for bottom_left, value in grid:
                if not (top_left.x == bottom_left.x and top_left.y < bottom_left.y and top_left != bottom_left):
                    continue
                for bottom_right, value in grid:
                    if not (
                        bottom_left.y == bottom_right.y
                        and top_right.x == bottom_right.x
                        and bottom_left != bottom_right
                        and top_right != bottom_right
                    ):
                        continue

                    top_side = top_right.x - top_left.x
                    right_side = bottom_right.y - top_right.y
                    left_side = bottom_left.y - top_left.y
                    bottom_side = bottom_right.x - bottom_left.x
                    if not (top_side == right_side == left_side == bottom_side):
                        continue
                    squares += 1
                    print(f"found square: {squares}")

    return squares


# TODO: very slow, but works, can probably come up with a much faster algorithm
def part_two(input_text: str) -> object:
    grid = Grid(input_text)
    # TODO: we should be able to have a better way than using a set
    squares = set()
    for top_left, value in grid:
        # we can skip all values to the left
        for top_right, value in grid.iter_partial(min_x=top_left.x + 1):
            if top_left == top_right:
                continue

            # we can skip all values to the top
            for bottom_left, value in grid.iter_partial(min_y=top_left.y + 1):
                if top_left == bottom_left:
                    continue

                # we can skip all values from the top and left
                for bottom_right, value in grid.iter_partial(min_x=bottom_left.x + 1, min_y=top_right.y + 1):
                    top_side = top_right.x - top_left.x
                    right_side = bottom_right.y - top_right.y
                    left_side = bottom_left.y - top_left.y
                    bottom_side = bottom_right.x - bottom_left.x

                    if not (top_side == right_side == left_side == bottom_side):
                        continue

                    diagonal_top_left_bottom_right = (bottom_right.x - top_left.x) + (bottom_right.y - top_left.y)
                    diagonal_top_right_bottom_left = (top_right.x - bottom_left.x) + (bottom_left.y - top_right.y)

                    if diagonal_top_left_bottom_right != diagonal_top_right_bottom_left:
                        continue

                    square = tuple(sorted((top_left, top_right, bottom_left, bottom_right)))
                    squares.add(square)
                    print(f"found square: {len(squares)}")

    return len(squares)
