from collections import Counter
from itertools import permutations

PATTERN = ["r", "o", "y", "g", "b", "v"]


def get_distance(current_color: str, next_color: str) -> int:
    current_position = PATTERN.index(current_color)
    next_position = PATTERN.index(next_color)
    return (
        (next_position - current_position) % len(PATTERN)
        # when the remainder is 0, it means we went throught the full pattern
        or len(PATTERN)
    )


def part_one(input_text: str) -> object:
    chars = list(input_text.replace("\n", ""))

    current_color = "r"
    total_distance = 0
    for next_color in chars:
        total_distance += get_distance(current_color, next_color)
        current_color = next_color

    return total_distance


def part_two(input_text: str) -> object:
    chars = Counter(list(input_text.replace("\n", "")))

    max_distance = 0
    for permutation in permutations(chars):
        current_color = "r"
        total_distance = 0
        for next_color in permutation:
            total_distance += get_distance(current_color, next_color) + ((chars[next_color] - 1) * len(PATTERN))
            current_color = next_color
        max_distance = max(max_distance, total_distance)

    return max_distance
