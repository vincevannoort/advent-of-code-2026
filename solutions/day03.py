from collections.abc import Generator
from typing import NamedTuple

from termcolor import colored


class Coordinate(NamedTuple):
    x: int
    y: int


class Grid:
    def __init__(self, input_text: str, markers: tuple[str, ...] = ("#",)) -> None:
        self.input_text = input_text
        self.markers = markers
        self.grid: dict[Coordinate, str] = {}

        # Insert marked items
        for y, line in enumerate(input_text.splitlines()):
            for x, char in enumerate(line):
                if char in self.markers:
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
        max_x: int | None = None,
        min_y: int = 0,
        max_y: int | None = None,
    ) -> Generator[tuple[Coordinate, str]]:
        yield from (
            (coordinate, value)
            for coordinate, value in self.grid.items()
            if coordinate.x >= min_x
            and coordinate.y >= min_y
            and (not max_x or coordinate.x < max_x)
            and (not max_y or coordinate.y < max_y)
        )


def part_one(input_text: str) -> object:
    grid = Grid(input_text)
    squares = 0

    for top_left, value in grid:
        for top_right, value in grid.iter_partial(
            min_x=top_left.x + 1,
            min_y=top_left.y,
            max_y=top_left.y + 1,
        ):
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

    return squares


def part_two(input_text: str) -> object:
    grid = Grid(input_text)
    squares = 0

    for top_left, value in grid:
        for top_right, value in grid.iter_partial(
            min_x=top_left.x + 1,
            min_y=top_left.y,
        ):
            if top_left == top_right:
                continue

            first_part = top_right.x - top_left.x
            second_part = top_right.y - top_left.y

            bottom_right = grid.get(Coordinate(top_right.x - second_part, top_right.y + first_part))
            bottom_left = grid.get(Coordinate(top_left.x - second_part, top_left.y + first_part))

            if bottom_right and bottom_left:
                squares += 1

    return squares
