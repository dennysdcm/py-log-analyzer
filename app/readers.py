from pathlib import Path
from typing import Iterable, Iterator


class FileLogReader:
    def __init__(self, path: Path):
        self.path = path

    def read_lines(self) -> Iterable[str]:
        with self.path.open("r", encoding="utf-8") as f:
            for line in f:
                yield line.rstrip("\n")


class StringLogReader:
    def __init__(self, text: str):
        self.text = text

    def read_lines(self) -> Iterable[str]:
        for line in self.text.splitlines():
            yield line
