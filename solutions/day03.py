from collections.abc import Generator
from typing import NamedTuple

from termcolor import colored


class Coordinate(NamedTuple):
    x: int
    y: int


class Grid:
    def __init__(self, input_text: str, marker: str = "#") -> None:
        self.input_text = input_text
        self.marker = marker
        self.grid: dict[Coordinate, str] = {}
        for y, line in enumerate(input_text.splitlines()):
            for x, char in enumerate(line):
                if char == self.marker:
                    self.grid[Coordinate(x, y)] = char

        # TODO: clean this up later
        # pyrefly: ignore[unbound-name]
        self.width = x + 1
        self.height = y + 1

    def __str__(self) -> str:
        return "\n".join(
            ["".join([self.grid.get(Coordinate(x, y), ".") for x in range(self.width)]) for y in range(self.height)]
        )

    def highlight(self, coordinates: list[Coordinate], color: str = "green") -> None:
        print("\n")
        print(
            "\n".join(
                [
                    "".join(
                        [
                            colored(self.grid[Coordinate(x, y)], color)
                            if Coordinate(x, y) in coordinates
                            else self.grid.get(Coordinate(x, y), ".")
                            for x in range(self.width)
                        ]
                    )
                    for y in range(self.height)
                ]
            ),
        )

    def get(self, index: Coordinate) -> str | None:
        return self.grid.get(index)

    def __iter__(self) -> Generator[tuple[Coordinate, str]]:
        yield from self.grid.items()

    def iter_partial(
        self,
        min_x: int = 0,
        min_y: int = 0,
    ) -> Generator[tuple[Coordinate, str]]:
        yield from (
            (coordinate, value)
            for coordinate, value in self.grid.items()
            if coordinate.x >= min_x and coordinate.y >= min_y
        )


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


def part_two(input_text: str) -> object:
    grid = Grid(input_text)
    squares = 0

    for top_left, value in grid:
        for top_right, value in grid.iter_partial(min_x=top_left.x + 1, min_y=top_left.y):
            if top_left == top_right:
                continue

            first_part = top_right.x - top_left.x
            second_part = top_right.y - top_left.y

            bottom_left = Coordinate(top_left.x - second_part, top_left.y + first_part)
            bottom_right = Coordinate(top_right.x - second_part, top_right.y + first_part)
            bottom_right = bottom_right if grid.get(bottom_right) else None
            bottom_left = bottom_left if grid.get(bottom_left) else None

            if bottom_right and bottom_left:
                squares += 1
                print(f"found square: {squares}")

    return squares
