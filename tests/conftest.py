import pytest

from log_analyzer.analyzer import Analyzer
from log_analyzer.readers import StringLogReader


@pytest.fixture
def sample_analyzer() -> Analyzer:
    text = """INFO start
ERROR boom
WARNING careful
INFO done
"""

    reader = StringLogReader(text)
    return Analyzer(reader)
