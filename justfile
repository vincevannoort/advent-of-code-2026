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
    uv run python -m pytest -s tests

_test-file day:
    @case "$1" in \
        [1-9]) day="0$1" ;; \
        0[1-9]|1[0-9]|2[0-5]) day="$1" ;; \
        *) echo "Day must be between 1 and 25" >&2; exit 1 ;; \
    esac; \
    file="tests/test_day${day}.py"; \
    if [ ! -f "$file" ]; then \
        echo "No tests found for day ${day}" >&2; exit 1; \
    fi; \
    printf '%s\n' "$file"

test-day day:
    @file=$(just _test-file "$1") || exit $?; \
    uv run python -m pytest "$file" -v -x -s

test-watch day="":
    @if [ -z "$1" ]; then \
        command='uv run python -m pytest -s tests'; \
    else \
        file=$(just _test-file "$1") || exit $?; \
        command="uv run python -m pytest $file -v -x -s"; \
    fi; \
    uv run watchfiles "$command" aoc solutions tests data/examples
