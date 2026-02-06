import logging
from pathlib import Path

import pytest

from log_analyzer.analyzer import Analyzer
from log_analyzer.readers import StringLogReader
from src.log_analyzer.readers import FileLogReader


def test_analyze_basic_log() -> None:
    text = """INFO start
ERROR boom
WARNING careful
INFO done
"""

    reader = StringLogReader(text)
    analyzer = Analyzer(reader)

    stats = analyzer.analyze()

    assert stats.lines == 4
    assert stats.errors == 1
    assert stats.warnings == 1
    assert stats.infos == 2


def test_analyze_with_fixture(sample_analyzer: Analyzer) -> None:
    stats = sample_analyzer.analyze()

    assert stats.lines == 4
    assert stats.errors == 1
    assert stats.warnings == 1
    assert stats.infos == 2


def test_analyzer_counts_lines_but_no_levels(tmp_path: Path) -> None:
    log_content = "hello\nworld\nsomething\n"

    log_file = tmp_path / "test.log"
    log_file.write_text(log_content, encoding="utf-8")

    reader = FileLogReader(log_file)
    analyzer = Analyzer(reader)

    stats = analyzer.analyze()

    assert stats.lines == 3
    assert stats.errors == 0
    assert stats.warnings == 0
    assert stats.infos == 0


def test_analyzer_counts_level(tmp_path: Path) -> None:
    log_content = """INFO something
ERROR something bad
WARNING careful odd
INFO another info
"""

    log_file = tmp_path / "test.log"
    log_file.write_text(log_content, encoding="utf-8")

    reader = FileLogReader(log_file)
    analyzer = Analyzer(reader)

    stats = analyzer.analyze()

    assert stats.lines == 4
    assert stats.errors == 1
    assert stats.warnings == 1
    assert stats.infos == 2


@pytest.mark.parametrize(
    "content,expected_errors,expected_warnings,expected_infos",
    [
        ("ERROR x\n", 1, 0, 0),
        ("WARNING x\n", 0, 1, 0),
        ("INFO x\n", 0, 0, 1),
        ("INFO x\nERROR y\n", 1, 0, 1),
    ],
)
def test_analyzer_various_inputs(
    tmp_path, content, expected_errors, expected_warnings, expected_infos
) -> None:
    path = tmp_path / "test.log"
    path.write_text(content, encoding="utf-8")

    stats = Analyzer(FileLogReader(path)).analyze()

    assert stats.errors == expected_errors
    assert stats.warnings == expected_warnings
    assert stats.infos == expected_infos


def test_analyzer_logs_start(caplog, tmp_path):
    path = tmp_path / "test.log"
    path.write_text("INFO hello\n", encoding="utf-8")

    with caplog.at_level(logging.DEBUG):
        Analyzer(FileLogReader(path)).analyze()

    assert "Starting analysis" in caplog.text
