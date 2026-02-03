from pathlib import Path

import pytest

from log_analyzer.errors import LogFileNotFoundError
from log_analyzer.readers import FileLogReader


def test_file_not_found() -> None:
    reader = FileLogReader(Path("not_exist.log"))

    with pytest.raises(LogFileNotFoundError):
        list(reader.read_lines())
