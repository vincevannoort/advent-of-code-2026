from collections import defaultdict
from itertools import combinations
from math import sqrt
from typing import NamedTuple

from pathfinding.core.graph import Graph
from pathfinding.core.node import GraphNode
from pathfinding.finder.dijkstra import DijkstraFinder


class Side(NamedTuple):
    points: tuple[int, int]
    shortest_path: list[GraphNode]
    length: int
    middle_node: GraphNode


def part_one(input_text: str) -> object:
    # Idea:
    # - Find corners
    # - Find middle of edges
    # - Find center by finding the middle of the middle of sides with length side
    connections = defaultdict(set)

    for line in input_text.splitlines():
        [start, ends] = line.split("-")
        for end in ends.split(","):
            connections[int(start)].add(int(end))
            connections[int(end)].add(int(start))

    corners = [start for start, ends in connections.items() if len(ends) == 2]
    side_length = int(sqrt(len(connections.keys())))

    dijkstra = DijkstraFinder()
    graph = Graph(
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

    sides = [
        Side(
            combination,
            shortest_path,
            len(shortest_path),
            shortest_path[len(shortest_path) // 2],
        )
        for combination in combinations(corners, 2)
        if (shortest_path := dijkstra.find_path(graph.node(combination[0]), graph.node(combination[1]), graph)[0])
        and len(shortest_path) == side_length
    ]

    opposite_sides = [
        two_sides
        for two_sides in combinations(sides, 2)
        if all(point not in two_sides[1].points for point in two_sides[0].points)
    ]

    middle_line: list[GraphNode] = dijkstra.find_path(
        opposite_sides[0][0].middle_node,
        opposite_sides[0][1].middle_node,
        graph,
    )[0]
    middle_point: GraphNode = middle_line[len(middle_line) // 2]
    return middle_point.node_id


def part_two(input_text: str) -> object:
    raise NotImplementedError
