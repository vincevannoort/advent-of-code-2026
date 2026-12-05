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

test *args:
    @day=; watch=; \
    for arg in "$@"; do \
        case "$arg" in \
            --watch) \
                if [ -n "$watch" ]; then echo "Duplicate option: --watch" >&2; exit 1; fi; \
                watch=1 ;; \
            -*) echo "Unknown option: $arg" >&2; exit 1 ;; \
            '') echo "Day must be between 1 and 25" >&2; exit 1 ;; \
            *) \
                if [ -n "$day" ]; then echo "Only one day may be specified" >&2; exit 1; fi; \
                day="$arg" ;; \
        esac; \
    done; \
    if [ -n "$day" ]; then \
        case "$day" in \
            [1-9]) day="0$day" ;; \
            0[1-9]|1[0-9]|2[0-5]) ;; \
            *) echo "Day must be between 1 and 25" >&2; exit 1 ;; \
        esac; \
        file="tests/test_day${day}.py"; \
        if [ ! -f "$file" ]; then \
            echo "No tests found for day ${day}" >&2; exit 1; \
        fi; \
        set -- "$file" -v -x -s; \
        command="uv run python -m pytest $file -v -x -s"; \
    else \
        set -- -s tests; \
        command='uv run python -m pytest -s tests'; \
    fi; \
    if [ -n "$watch" ]; then \
        uv run watchfiles "$command" aoc solutions tests data/examples; \
    else \
        uv run python -m pytest "$@"; \
    fi
