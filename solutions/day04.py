from collections import Counter
from collections.abc import Generator
from copy import copy
from itertools import product
from math import ceil
from typing import NewType

from rich.pretty import pprint

COLORS = ["r", "o", "y", "g", "b", "v"]
WILDCARD = "?"
Barcode = NewType("Barcode", list[str])
Instruction = NewType("Instruction", list[str])
ColorOptions = NewType("ColorOptions", set[str])


def valid_instruction(barcode: Barcode, instruction: Instruction) -> bool:
    repeat = ceil(len(barcode) / len(instruction))
    completed_instruction = Instruction((instruction * repeat)[: len(barcode)])
    for a, b in zip(barcode, completed_instruction):
        if a == WILDCARD:
            continue
        if a != b:
            return False
    return True


def instruction_options(barcode: Barcode, instruction: Instruction) -> Generator[Instruction]:

    wildcard_count = Counter(instruction).get(WILDCARD)
    if not wildcard_count:
        yield instruction
        return None

    print()
    wildcards: list[ColorOptions] = []
    for i, color in enumerate(instruction):
        color_options: set[str] = set()
        if color is not WILDCARD:
            continue
        for j in range(i + len(instruction), len(barcode), len(instruction)):
            color_options.add(barcode[j])

        pprint(color_options)
        if not color_options:
            # TODO: something smart here
            wildcards.append(ColorOptions(set(COLORS)))
        elif color_options == set(WILDCARD):
            # TODO: or here
            wildcards.append(ColorOptions(set(COLORS)))
        else:
            wildcards.append(ColorOptions(color_options))

    wildcard_options = product(*wildcards)
    pprint(
        {
            "barcode": barcode,
            "instruction": instruction,
            "wildcards": wildcards,
        }
    )

    for wildcard_option in wildcard_options:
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
            barcode=barcode,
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
