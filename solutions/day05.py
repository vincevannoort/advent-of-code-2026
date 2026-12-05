from itertools import product

type ButtonCombination = tuple[
    str,
    str | None,
    str | None,
]


def press_button(
    *,
    number: str,
    button: str,
) -> str:

    match button:
        # Number
        case str(button) if button.startswith("[") and button.endswith("]") and button[1:-1].isdigit():
            return button[1] if number == "0" else number + button[1]
        # Times
        case str(button) if "*" in button:
            return str(int(number or 0) * int(button[-2]))
        # Division
        case str(button) if "/" in button:
            return str(int(number or 0) // int(button[-2]))
        # Replace
        case str(button) if "->" in button:
            return number.replace(button[1], button[-2])
        # Octal
        case str(button) if "oct" in button:
            return format(int(number or 0), "o")
        # Backspace
        case str(button) if "bksp" in button:
            return number[:-1] or "0"
        case _:
            raise Exception("unhandled button")  # noqa: TRY002


def press_buttons(buttons: ButtonCombination) -> int:
    total: str = "0"

    for button in buttons:
        total = (
            press_button(
                number=total,
                button=button,
            )
            if button
            else total
        )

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


# def compute_possible_digits(
#     digits: tuple[
#         set[int],
#         set[int],
#         set[int],
#         set[int],
#     ],
# ) -> tuple[
#     set[int],
#     set[int],
#     set[int],
#     set[int],
# ]:
#     test = [
#         operation(digit1, digit2) for operation in [__add__, __mul__] for (digit1, digit2) in product(numbers, numbers)
#     ]
#     # return (set(), set(), set(), set())


def compute_next_numbers(numbers: set[str], buttons: list[str]) -> set[str]:
    new_numbers = {
        new_number
        for button in buttons
        for number in numbers
        if (
            new_number := press_button(
                number=number,
                button=button,
            )
        )
        and len(new_number) <= 4
    }
    return numbers.union(new_numbers)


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
    # - Try every possible action, until there are no actions to be done
    buttons = input_text.split()

    # Press buttons until there are no possible new actions
    numbers = {"0"}
    while True:
        unique_numbers = len(numbers)
        numbers = compute_next_numbers(numbers, buttons)
        # No new numbers were discovered given our buttons, which means we will never uncover new numbers
        if unique_numbers == len(numbers):
            break

    return sum([int(number) for number in numbers])
