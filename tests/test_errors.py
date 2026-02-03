import pytest

from app.analyzer import Analyzer
from app.errors import EmptyLogError
from app.readers import StringLogReader


def test_empty_log_raises_error() -> None:
    reader = StringLogReader("")
    analyzer = Analyzer(reader)

    with pytest.raises(EmptyLogError):
        analyzer.analyze()
