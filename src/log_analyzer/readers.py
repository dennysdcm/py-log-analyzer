import logging
from pathlib import Path
from typing import Iterable

from log_analyzer.errors import LogFileNotFoundError, LogReadError

logger = logging.getLogger(__name__)


class FileLogReader:
    def __init__(self, path: Path):
        self.path = path

    def read_lines(self) -> Iterable[str]:
        if not self.path.exists():
            logger.error("Log file not found %s", self.path)
            raise LogFileNotFoundError(f"Log file not found: {self.path}")

        logger.debug("Started reading log file: %s", self.path)
        try:
            with self.path.open("r", encoding="utf-8") as f:
                for line in f:
                    yield line.rstrip("\n")
        except OSError as e:
            raise LogReadError(f"Failed to read log file {self.path}") from e

        logger.debug("Completed reading log file: %s", self.path)


class StringLogReader:
    def __init__(self, text: str):
        self.text = text

    def read_lines(self) -> Iterable[str]:
        for line in self.text.splitlines():
            yield line
