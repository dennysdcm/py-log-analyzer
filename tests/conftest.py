import pytest

from app.analyzer import Analyzer
from app.readers import StringLogReader


@pytest.fixture
def sample_analyzer() -> Analyzer:
    text = """INFO start
ERROR boom
WARNING careful
INFO done
"""

    reader = StringLogReader(text)
    return Analyzer(reader)
