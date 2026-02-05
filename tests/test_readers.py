from pathlib import Path

import pytest

from log_analyzer.errors import LogFileNotFoundError
from log_analyzer.readers import FileLogReader


def test_file_not_found() -> None:
    reader = FileLogReader(Path("not_exist.log"))

    with pytest.raises(LogFileNotFoundError):
        list(reader.read_lines())


def test_file_log_reader_reads_lines(tmp_path: Path) -> None:
    content = "line1\nline2\nline3\n"
    path = tmp_path / "test.log"
    path.write_text(content, encoding="utf-8")

    reader = FileLogReader(path)
    lines = list(reader.read_lines())

    assert lines == ["line1", "line2", "line3"]
