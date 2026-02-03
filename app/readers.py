from pathlib import Path


class FileLogReader:
    def __init__(self, path: Path):
        self.path = path

    def read_lines(self) -> list[str]:
        return self.path.read_text(encoding="utf-8").splitlines()
