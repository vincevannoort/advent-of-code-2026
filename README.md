# Advent of Code 2026

Solutions for [Advent of Code](https://adventofcode.com/) in Python.
Inspired by [advent-of-code-rust](https://github.com/fspoettel/advent-of-code-rust).

## Requirements

- [Nix](https://nixos.org/download/) with flakes enabled
- [direnv](https://direnv.net/) with its shell hook enabled

The Nix dev shell provides Python 3.15, [just](https://github.com/casey/just),
and [uv](https://docs.astral.sh/uv/). UV manages the project environment and
Python dependencies, including [Typer](https://typer.tiangolo.com/) for the CLI.

## Setup

The checked-in `.envrc` uses the Nix flake to activate the development shell
when you enter the repository. Approve it once, then set up the UV environment:

```sh
direnv allow
just setup
```

Direnv now activates the Nix dev shell whenever you enter the repository.
Without direnv, enter the same shell manually with `nix develop`.

Add any third-party dependency with `uv add PACKAGE`; use
`uv add --dev PACKAGE` for development-only tools.

## Scaffold a day

From the repository root, create a solution, input, example, and example-test
template for a day:

```sh
just scaffold 1
```

This creates `solutions/day01.py`, `data/inputs/01.txt`,
`data/examples/01.txt`, and `tests/test_day01.py`. Scaffolding will not
overwrite existing files. The generated example tests are skipped until you
fill in the expected answers and remove the corresponding `@pytest.mark.skip`
decorators.

During December, scaffold the current day with:

```sh
just today
```

## Solve a day

Implement `part_one(input_text)` and `part_two(input_text)` in the day's
solution module, then run it against your puzzle input:

```sh
just solve 1
```

Run against the example, or select a specific part:

```sh
just solve 1 --example
just solve 1 --example 2
just solve 1 --part 1
```

The default example is `data/examples/01.txt`; additional examples use names
such as `data/examples/01-2.txt`.

Run every day with a solution module:

```sh
just all
just all --example
```

## Tests

Run the example tests with pytest:

```sh
just test
```

Run one day's tests, stopping at the first failure:

```sh
just test-day 2
```

Rerun all tests automatically when code, tests, or example inputs change:

```sh
just test-watch
```

Watch just one day's tests with `just test-watch 2`. Both watch commands
observe all solution code, tests, and example inputs. Stop them with Ctrl+C.

The test commands disable pytest's output capture, so printed output is visible
as it happens and terminal-aware color libraries can detect an interactive
terminal. If output is redirected and you still want colors, use
`FORCE_COLOR=1 just test` (unless `NO_COLOR` is set).

Scaffolded tests read the corresponding example file. Replace the placeholder
expected answers and remove the skip decorators to enable each test. Pytest
also runs the existing `unittest`-style tests.

## Layout

```text
aoc/                 Command-line interface
data/
  examples/          Public sample inputs
  inputs/            Your puzzle inputs (ignored by git)
  puzzles/           Optional puzzle notes
solutions/           One module per day
tests/               Example tests
```

Input files are intentionally excluded from version control. Add your own
inputs to `data/inputs/`; the template does not download or submit answers.
