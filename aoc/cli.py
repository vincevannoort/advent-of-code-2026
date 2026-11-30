import importlib
import re
import sys
import time
from collections.abc import Callable
from datetime import date
from enum import Enum
from pathlib import Path
from textwrap import dedent
from types import ModuleType
from typing import Annotated

import typer

ROOT = Path(__file__).resolve().parent.parent
app = typer.Typer(
    help="Scaffold and run Advent of Code solutions.",
    add_completion=False,
)

Day = Annotated[
    int,
    typer.Argument(
        min=1,
        max=25,
    ),
]
Example = Annotated[
    int | None,
    typer.Option(
        min=1,
        metavar="[NUMBER]",
        help="Use an example input (default: 1).",
    ),
]


class Part(str, Enum):
    ONE = "1"
    TWO = "2"
    BOTH = "both"


PartOption = Annotated[Part, typer.Option(help="Select which part to run.")]


class CliError(Exception):
    """An expected command-line error."""


def example_path(day: int, example: int) -> Path:
    suffix = "" if example == 1 else f"-{example}"
    return ROOT / "data" / "examples" / f"{day:02d}{suffix}.txt"


def input_path(day: int, example: int | None) -> Path:
    if example is not None:
        return example_path(day, example)
    return ROOT / "data" / "inputs" / f"{day:02d}.txt"


def load_solution(day: int) -> ModuleType:
    module_name = f"solutions.day{day:02d}"
    try:
        return importlib.import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name != module_name:
            raise
        raise CliError(f"No solution module found for day {day:02d}") from error


def run_part(
    solution: ModuleType,
    input_text: str,
    part_number: int,
) -> None:
    part_name = "part_one" if part_number == 1 else "part_two"
    solve: Callable[[str], object] = getattr(solution, part_name)
    start = time.perf_counter()
    answer = solve(input_text)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"Part {part_number}: {answer} ({elapsed_ms:.3f} ms)")


def run_day(
    day: int, example: int | None, part: str, show_header: bool = False
) -> None:
    path = input_path(day, example)
    try:
        input_text = path.read_text(encoding="utf-8")
    except FileNotFoundError as error:
        raise CliError(f"Input file not found: {path.relative_to(ROOT)}") from error
    solution = load_solution(day)

    if show_header:
        print(f"Day {day:02d}")
        print("-" * 7)
    parts = (1, 2) if part == "both" else (int(part),)
    for part_number in parts:
        run_part(solution, input_text, part_number)


def scaffold_day(day: int) -> None:
    day_name = f"day{day:02d}"
    paths = {
        ROOT / "solutions" / f"{day_name}.py": dedent("""\
            def part_one(input_text: str) -> object:
                raise NotImplementedError


            def part_two(input_text: str) -> object:
                raise NotImplementedError
            """),
        ROOT / "data" / "inputs" / f"{day:02d}.txt": "",
        ROOT / "data" / "examples" / f"{day:02d}.txt": "",
        ROOT / "tests" / f"test_{day_name}.py": dedent(f"""\
            import unittest
            from pathlib import Path

            from solutions.{day_name} import part_one, part_two

            EXAMPLE = (
                Path(__file__).resolve().parents[1] / "data" / "examples" / "{day:02d}.txt"
            )


            class Day{day:02d}ExampleTests(unittest.TestCase):
                def test_part_one(self):
                    self.skipTest("Replace with the example answer, then remove this line")
                    self.assertEqual(part_one(EXAMPLE.read_text(encoding="utf-8")), None)

                def test_part_two(self):
                    self.skipTest("Replace with the example answer, then remove this line")
                    self.assertEqual(part_two(EXAMPLE.read_text(encoding="utf-8")), None)
            """),
    }

    existing = [path for path in paths if path.exists()]
    if existing:
        names = ", ".join(str(path.relative_to(ROOT)) for path in existing)
        raise CliError(f"Refusing to overwrite existing file(s): {names}")

    for path, content in paths.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as file:
            file.write(content)
        print(f"Created {path.relative_to(ROOT)}")
    print(f"\nRun your solution with: just solve {day:02d}")


def available_days() -> list[int]:
    return sorted(
        int(match.group(1))
        for path in (ROOT / "solutions").glob("day*.py")
        if (match := re.fullmatch(r"day(\d{2})", path.stem))
        and 1 <= int(match.group(1)) <= 25
    )


@app.command()
def scaffold(day: Day) -> None:
    """Create files for a day."""
    scaffold_day(day)


@app.command()
def solve(day: Day, example: Example = None, part: PartOption = Part.BOTH) -> None:
    """Run a day's solution."""
    run_day(day, example, part.value)


@app.command("all")
def solve_all(example: Example = None, part: PartOption = Part.BOTH) -> None:
    """Run every available solution."""
    days = available_days()
    if not days:
        raise CliError("No solution modules found in solutions/")
    for index, day in enumerate(days):
        if index:
            print()
        run_day(day, example, part.value, show_header=True)


@app.command()
def today() -> None:
    """Scaffold today's puzzle during December."""
    current_date = date.today()
    if current_date.month != 12 or current_date.day > 25:
        raise CliError("the today command is only available from December 1 to 25")
    scaffold_day(current_date.day)


def normalize_example_args(argv: list[str]) -> list[str]:
    # Typer options require a value; keep the existing bare --example shorthand.
    result = []
    for index, arg in enumerate(argv):
        if arg == "--":
            result.extend(argv[index:])
            break
        result.append(arg)
        if arg == "--example":
            next_arg = argv[index + 1] if index + 1 < len(argv) else None
            if next_arg is None or (
                next_arg.startswith("-")
                and next_arg != "-"
                and not next_arg[1:].isdigit()
            ):
                result.append("1")
    return result


def main(argv: list[str] | None = None) -> None:
    try:
        app(
            args=normalize_example_args(sys.argv[1:] if argv is None else argv),
            prog_name="python -m aoc",
        )
    except CliError as error:
        typer.echo(f"Error: {error}", err=True)
        raise SystemExit(1) from error
