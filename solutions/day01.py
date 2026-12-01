from collections import Counter
from functools import reduce
from heapq import nsmallest
from operator import itemgetter


def part_one(input_text: str) -> object:
    ids = map(int, input_text.splitlines())
    most_common_ids = [key for key, value in Counter(ids).most_common(3)]
    return reduce(lambda x, y: x * y, most_common_ids)


def part_two(input_text: str) -> object:
    ids = map(int, input_text.splitlines())
    least_common_ids = [
        key
        # Adjusted implementation from `most_common`
        for key, value in nsmallest(
            3,
            Counter(ids).items(),
            key=itemgetter(1),
        )
    ]
    return reduce(lambda x, y: x * y, least_common_ids)
