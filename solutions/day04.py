from collections import Counter
from collections.abc import Generator
from copy import copy
from itertools import product
from math import ceil
from typing import NewType

COLORS = ["r", "o", "y", "g", "b", "v"]
WILDCARD = "?"
Barcode = NewType("Barcode", list[str])
Instruction = NewType("Instruction", list[str])


def valid_instruction(barcode: Barcode, instruction: Instruction) -> bool:
    repeat = ceil(len(barcode) / len(instruction))
    completed_instruction = Instruction((instruction * repeat)[: len(barcode)])
    for a, b in zip(barcode, completed_instruction):
        if a == WILDCARD:
            continue
        if a != b:
            return False
    return True


def instruction_options(instruction: Instruction) -> Generator[Instruction]:
    wildcards = Counter(instruction).get(WILDCARD)

    if not wildcards:
        yield instruction
        return None

    # TODO: there must be a smarter way to know chich colors to try based on the barcode
    wildcard_options = product(COLORS, repeat=wildcards)

    for wildcard_option in list(wildcard_options):
        # Complete instruction using wildcards.
        test_instruction = copy(instruction)
        for color in wildcard_option:
            test_instruction[test_instruction.index(WILDCARD)] = color

        yield test_instruction

    return None


def find_instruction(barcode: Barcode) -> list[str]:
    if set(barcode) == set(WILDCARD):
        return list(COLORS[0])

    for index in range(len(barcode)):
        for instruction in instruction_options(
            instruction=Instruction(barcode[: index + 1]),
        ):
            if valid_instruction(barcode, instruction):
                return instruction

    raise Exception("Could not find instruction")  # noqa: TRY002


def part_one(input_text: str) -> object:
    total = 0
    barcodes = input_text.splitlines()
    for barcode in barcodes:
        instruction = find_instruction(Barcode(list(barcode)))
        total += len(instruction)
    return total


def part_two(input_text: str) -> object:
    barcode = input_text.replace("\n", "")
    instruction = find_instruction(Barcode(list(barcode)))
    return len(instruction)
