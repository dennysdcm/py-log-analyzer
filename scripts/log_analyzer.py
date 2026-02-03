from pathlib import Path

from log_analyzer.log_analyzer import FileLogReader

from log_analyzer.analyzer import Analyzer
from log_analyzer.errors import LogAnalyzerError


def main() -> None:
    log_file: Path = Path("app.log")

    try:
        reader = FileLogReader(log_file)
        analyzer = Analyzer(reader)
        stats = analyzer.analyze()
    except LogAnalyzerError as e:
        print(f"Error: {e}")
        return

    print(f"Lines: {stats.lines}")
    print(f"Errors: {stats.errors}")
    print(f"Warnings: {stats.warnings}")
    print(f"Infos: {stats.infos}")


if __name__ == "__main__":
    main()
