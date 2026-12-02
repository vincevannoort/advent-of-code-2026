from collections import Counter
from itertools import permutations

pattern = ["r", "o", "y", "g", "b", "v"]


def get_distance(current: str, next: str) -> int:
    current_position = pattern.index(current)
    next_position = pattern.index(next)
    distance = next_position - current_position
    return 6 if distance == 0 else (distance if distance > 0 else 6 + distance)


# TODO: requires some refactoring, might use some modulo
def part_one(input_text: str) -> object:
    chars = list(input_text.replace("\n", ""))

    current = "r"
    total_distance = 0
    for next in chars:
        total_distance += get_distance(current, next)
        current = next

    return total_distance


# TODO: requires some refactoring, might use some modulo
def part_two(input_text: str) -> object:
    chars = Counter(list(input_text.replace("\n", "")))

    max_distance = 0
    for permutation in list(permutations(chars.keys())):
        current = "r"
        total_distance = 0
        for next in permutation:
            total_distance += get_distance(current, next) + ((chars[next] - 1) * 6)
            current = next
        max_distance = max(max_distance, total_distance)

    return max_distance
