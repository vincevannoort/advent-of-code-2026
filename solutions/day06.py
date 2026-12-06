from collections import defaultdict
from itertools import combinations
from math import sqrt
from typing import Literal, NamedTuple

from pathfinding.core.graph import Graph
from pathfinding.core.node import GraphNode
from pathfinding.finder.dijkstra import DijkstraFinder
from pathfinding.finder.finder import Finder

from utils.grid import Coordinate, Grid


class Side(NamedTuple):
    points: tuple[int, int]
    shortest_path: list[GraphNode]
    length: int
    middle_node: GraphNode


def parse_connections(input_text: str) -> dict[int, set[int]]:
    connections: dict[int, set[int]] = defaultdict(set)
    for line in input_text.splitlines():
        [start, ends] = line.split("-")
        for end in ends.split(","):
            connections[int(start)].add(int(end))
            connections[int(end)].add(int(start))
    return connections


def build_graph(connections: dict[int, set[int]]) -> Graph:
    return Graph(
        edges=[
            [
                start,
                end,
                1,
            ]
            for start, ends in connections.items()
            for end in ends
        ],
        bi_directional=True,
    )


def find_grid_sides(
    connections: dict[int, set[int]],
    graph: Graph,
    algorithm: Finder,
) -> tuple[Side, Side]:
    corners = [start for start, ends in connections.items() if len(ends) == 2]
    side_length = int(sqrt(len(connections.keys())))

    sides = [
        Side(
            combination,
            shortest_path,
            len(shortest_path),
            shortest_path[len(shortest_path) // 2],
        )
        for combination in combinations(corners, 2)
        if (shortest_path := algorithm.find_path(graph.node(combination[0]), graph.node(combination[1]), graph)[0])
        and len(shortest_path) == side_length
    ]

    opposite_sides = [
        two_sides
        for two_sides in combinations(sides, 2)
        if all(point not in two_sides[1].points for point in two_sides[0].points)
    ]

    first_pair = next(iter(opposite_sides))
    return first_pair


def part_one(input_text: str) -> object:
    # Idea:
    # - Find corners
    # - Find middle of edges
    # - Find center by finding the middle of the middle of sides with length side
    connections = parse_connections(input_text)
    dijkstra = DijkstraFinder()
    graph = build_graph(connections)
    first_pair = find_grid_sides(connections, graph, dijkstra)
    middle_line: list[GraphNode] = dijkstra.find_path(
        first_pair[0].middle_node,
        first_pair[1].middle_node,
        graph,
    )[0]
    middle_point: GraphNode = middle_line[len(middle_line) // 2]
    return middle_point.node_id


def part_two(
    input_text: str,
    fixed_coordinates: dict[Literal[1, 2, 3], Coordinate] | None = None,
    id: int = 2026,
) -> object:
    # Idea:
    # - Find complete grid
    # - Find opposite sides
    # - Find shortest path between all side points, should construct whole grid
    # - Orient in 4 possible ways
    # - Find orientation that mtches
    # - Idea, find relative position from one another given the
    # Problem:
    # - Grid is offset, makes finding the right spot harder

    if fixed_coordinates is None:
        fixed_coordinates = {
            1: Coordinate(47, 30),
            2: Coordinate(29, 59),
            3: Coordinate(56, 35),
        }

    connections = parse_connections(input_text)
    dijkstra = DijkstraFinder()
    graph = build_graph(connections)
    first_pair = find_grid_sides(connections, graph, dijkstra)
    side_length = first_pair[0].length

    grid: Grid[int] = Grid(side_length, side_length)
    rows = zip(first_pair[0].shortest_path, reversed(first_pair[1].shortest_path))
    for y, (point1, point2) in enumerate(rows):
        columns: list[GraphNode] = dijkstra.find_path(point1, point2, graph)[0]
        for x, column in enumerate(columns):
            grid.grid[Coordinate(x, y)] = int(str(column.node_id))

    # These points should help orient the grid
    point1 = grid.find_coordinate_by_value(1)
    point2 = grid.find_coordinate_by_value(2)
    point3 = grid.find_coordinate_by_value(3)

    # TODO:
    # - After orienting it should just be a translation, then we find the point
    # - The relative position between the points should help us

    # # TODO: it also needs to move
    # # Flip and rotate this grid
    # for rotation in [0, 90, 180, 270]:
    #     # check
    #     # flip once check again
    #     ...
