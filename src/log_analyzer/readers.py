from pathlib import Path
from typing import Iterable

from log_analyzer.errors import LogFileNotFoundError, LogReadError


class FileLogReader:
    def __init__(self, path: Path):
        self.path = path

    def read_lines(self) -> Iterable[str]:
        if not self.path.exists():
            raise LogFileNotFoundError(f"Log file not found: {self.path}")

        try:
            with self.path.open("r", encoding="utf-8") as f:
                for line in f:
                    yield line.rstrip("\n")
        except OSError as e:
            raise LogReadError(f"Failed to read log file {self.path}") from e


class StringLogReader:
    def __init__(self, text: str):
        self.text = text

    def read_lines(self) -> Iterable[str]:
        for line in self.text.splitlines():
            yield line
