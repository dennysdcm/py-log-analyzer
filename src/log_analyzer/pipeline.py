from typing import Iterable, Iterator


def filter_contains(lines: Iterable[str], token: str) -> Iterator[str]:
    for line in lines:
        if token in line:
            yield line


def normalize(lines: Iterable[str]) -> Iterator[str]:
    for line in lines:
        yield line.strip()
