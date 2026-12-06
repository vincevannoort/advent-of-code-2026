from collections.abc import Generator
from typing import NamedTuple

from termcolor import colored


class Coordinate(NamedTuple):
    x: int
    y: int


class Grid[T]:
    def __init__(self, width: int, height: int) -> None:
        self.grid: dict[Coordinate, T] = {}
        self.width = width
        self.height = height

    def __str__(self) -> str:
        return "\n".join(
            [
                "".join([str(self.grid.get(Coordinate(x, y), ".")) for x in range(self.width)])
                for y in range(self.height)
            ]
        )

    def highlight(self, coordinates: list[Coordinate], color: str = "green") -> None:
        print("\n")
        print(
            "\n".join(
                [
                    "".join(
                        [
                            colored(str(self.grid[Coordinate(x, y)]), color)
                            if Coordinate(x, y) in coordinates
                            else str(self.grid.get(Coordinate(x, y), "."))
                            for x in range(self.width)
                        ]
                    )
                    for y in range(self.height)
                ]
            ),
        )

    def get(self, index: Coordinate) -> T | None:
        return self.grid.get(index)

    def find_coordinate_by_value(self, value: T) -> Coordinate:
        return next(k for k, v in self.grid.items() if v == value)

    def __iter__(self) -> Generator[tuple[Coordinate, T]]:
        yield from self.grid.items()

    def iter_partial(
        self,
        min_x: int = 0,
        max_x: int | None = None,
        min_y: int = 0,
        max_y: int | None = None,
    ) -> Generator[tuple[Coordinate, T]]:
        yield from (
            (coordinate, value)
            for coordinate, value in self.grid.items()
            if coordinate.x >= min_x
            and coordinate.y >= min_y
            and (not max_x or coordinate.x < max_x)
            and (not max_y or coordinate.y < max_y)
        )
