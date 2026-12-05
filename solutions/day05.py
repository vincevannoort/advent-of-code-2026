from itertools import product

from rich.pretty import pprint

type ButtonCombination = tuple[
    str,
    str | None,
    str | None,
]


def press_buttons(buttons: ButtonCombination) -> int:
    total: str = "0"

    for button in buttons:
        match button:
            # Number
            case str(button) if button.startswith("[") and button.endswith("]") and button[1:-1].isdigit():
                total = button[1] if total == "0" else total + button[1]
            # Times
            case str(button) if "*" in button:
                total = str(int(total or 0) * int(button[-2]))
            # Division
            case str(button) if "/" in button:
                total = str(int(total or 0) // int(button[-2]))
            # Replace
            case str(button) if "->" in button:
                total = total.replace(button[1], button[-2])
            # Octal
            case str(button) if "oct" in button:
                total = format(int(total or 0), "o")
            # Backspace
            case str(button) if "bksp" in button:
                total = total[:-1] or "0"
            # No button press
            case None:
                break
            case _:
                raise Exception("unhandled button")  # noqa: TRY002

    return int(total or 0)


def part_one(input_text: str) -> object:
    buttons = input_text.split()

    button_combinations: list[ButtonCombination] = [
        button_combination
        for button in buttons
        for button_combination in list(
            product(
                [button],
                buttons + [None],
                buttons + [None],
            )
        )
    ]

    numbers = set()
    for buttons in button_combinations:
        numbers.add(press_buttons(buttons))

    return sum(numbers)


def is_reachable(number: tuple[int, int, int, int]) -> bool:
    return False


def part_two(input_text: str) -> object:
    # Given:
    # - Any number of button presses
    # - Screen fits maximum 4 numbers
    # Ideas:
    # - Some actions cancel each other out
    # - Some actions do not do anything given certain state
    # - Given these numbers many numbers probably are unreachable
    # - Approach it backwards
    # - Calculate possible for every number position
    # - Some smart maths to
    # - Between 0 < 35332647 < 49995000 (sum of every number up to 10^4)
    # - Button instructions are all uneven numbers

    buttons = input_text.split()

    # Determine possible numbers per location
    digits = [0] + [
        int(digit)
        for button in buttons
        if button.startswith("[") and button.endswith("]") and (digit := button[1:-1]) and digit.isdigit()
    ]

    # given these digits, how do we determine what digits can be reached?
    while True:
        break

    pprint(digits)

    reachable_numbers = 0
    for a, b, c, d in product(range(10), range(10), range(10), range(10)):
        if is_reachable((a, b, c, d)):
            reachable_numbers += 1

    return reachable_numbers
