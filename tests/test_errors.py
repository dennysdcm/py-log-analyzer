import pytest

from log_analyzer.analyzer import Analyzer
from log_analyzer.errors import EmptyLogError
from log_analyzer.readers import StringLogReader


def test_empty_log_raises_error() -> None:
    reader = StringLogReader("")
    analyzer = Analyzer(reader)

    with pytest.raises(EmptyLogError):
        analyzer.analyze()
