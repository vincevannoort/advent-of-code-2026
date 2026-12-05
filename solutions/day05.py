from itertools import product

type ButtonCombination = tuple[
    str | None,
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
                [button, None],
                buttons + [None],
                buttons + [None],
            )
        )
    ]

    numbers = set()
    for buttons in button_combinations:
        numbers.add(press_buttons(buttons))

    return sum(numbers)


def part_two(input_text: str) -> object:
    raise NotImplementedError
