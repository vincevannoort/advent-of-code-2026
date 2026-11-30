set positional-arguments

default:
    @just --list

setup:
    uv sync

scaffold day:
    uv run python -m aoc scaffold "$@"

today:
    uv run python -m aoc today

solve day *args:
    uv run python -m aoc solve "$@"

all *args:
    uv run python -m aoc all "$@"

test:
    uv run python -m unittest discover -s tests
