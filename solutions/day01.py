from collections import Counter
from heapq import nsmallest
from math import prod
from operator import itemgetter


def part_one(input_text: str) -> int:
    most_common_ids = Counter(map(int, input_text.splitlines())).most_common(3)
    return prod(key for key, _ in most_common_ids)


def part_two(input_text: str) -> int:
    least_common_ids = nsmallest(3, Counter(map(int, input_text.splitlines())).items(), key=itemgetter(1))
    return prod(key for key, _ in least_common_ids)
