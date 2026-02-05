from pathlib import Path

import pytest

from log_analyzer.analyzer import Analyzer
from log_analyzer.errors import EmptyLogError
from log_analyzer.readers import FileLogReader, StringLogReader


def test_empty_log_raises_error() -> None:
    reader = StringLogReader("")
    analyzer = Analyzer(reader)

    with pytest.raises(EmptyLogError):
        analyzer.analyze()


def test_analyzer_empty_file_raises(tmp_path: Path) -> None:
    log_file = tmp_path / "empty.log"
    log_file.write_text("", encoding="utf-8")

    reader = FileLogReader(log_file)
    analyzer = Analyzer(reader)

    with pytest.raises(EmptyLogError):
        analyzer.analyze()
