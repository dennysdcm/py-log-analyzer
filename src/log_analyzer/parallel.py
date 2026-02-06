from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path


def count_lines_in_file(path: Path) -> int:
    # I/O-bound
    with path.open("r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def cpu_heavy_parse(text: str) -> int:
    # simulate CPU heavy work
    total = 0
    for ch in text:
        total += ord(ch) * ord(ch)

    return total


def count_lines_threaded(paths: list[Path], workers: int = 4) -> list[int]:
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(count_lines_in_file, paths))


def parse_cpu_multiprocess(texts: list[str], workers: int | None = None) -> list[int]:
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(cpu_heavy_parse, texts))
