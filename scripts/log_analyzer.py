from pathlib import Path

from app.readers import FileLogReader
from app.analyzer import Analyzer


def main() -> None:
    log_file: Path = Path("app.log")

    if not log_file.exists():
        print("Log file not found.")
        return

    reader = FileLogReader(log_file)
    analyzer = Analyzer(reader)

    stats = analyzer.analyze()

    print(f"Lines: {stats.lines}")
    print(f"Errors: {stats.errors}")
    print(f"Warnings: {stats.warnings}")
    print(f"Infos: {stats.infos}")


if __name__ == "__main__":
    main()
