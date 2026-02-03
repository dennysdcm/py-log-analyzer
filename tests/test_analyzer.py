from log_analyzer.analyzer import Analyzer
from log_analyzer.readers import StringLogReader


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
