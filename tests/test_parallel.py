import tempfile
from pathlib import Path

from log_analyzer.parallel import count_lines_threaded, parse_cpu_multiprocess


def test_count_lines_threaded():
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i in range(3):
            p = Path(tmp) / f"f{i}.txt"
            p.write_text("a\nb\nc\n", encoding="utf-8")
            paths.append(p)

        results = count_lines_threaded(paths, workers=2)
        assert results == [3, 3, 3]


def test_parse_cpu_multiprocesses():
    texts = ["abc", "def", "ghi"]
    results = parse_cpu_multiprocess(texts, workers=2)

    assert len(results) == 3
    assert all(isinstance(r, int) for r in results)
