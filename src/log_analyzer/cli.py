import argparse
import logging
import os
import tracemalloc
from pathlib import Path

from log_analyzer.analyzer import Analyzer
from log_analyzer.errors import LogAnalyzerError
from log_analyzer.logging_config import setup_logging
from log_analyzer.readers import FileLogReader


def configure_logging(verbosity: int) -> None:
    if verbosity >= 2:
        level = logging.DEBUG
    elif verbosity == 1:
        level = logging.INFO
    else:
        level = logging.WARNING

    logging.basicConfig(
        level=level, format="%(asctime)s %(levelname)s [%(name)s] %(message)s"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="log-analyzer", description="Analyze log files and print basic statistics"
    )

    parser.add_argument("path", type=Path, help="Path to the log file to analyze")

    parser.add_argument(
        "--log-level",
        default=None,
        help="Logging Level (DEBUG, INFO, WARNING, ERROR, CRITICAL)",
    )

    parser.add_argument(
        "--show-info",
        action="store_true",
        help="Show INFO count (can be disabled via env var)",
    )

    parser.add_argument(
        "--fail-on-warnings", action="store_true", help="Exit with error if warning > 0"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.log_level:
        os.environ["LOG_LEVEL"] = args.log_level

    setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("Analyzing file: %s", args.path)
    show_info_env = os.getenv("LOG_ANALYZER_SHOW_INFO")

    if show_info_env is not None:
        show_info = show_info_env.lower() in ("1", "true", "yes", "on")
    else:
        show_info = args.show_info

    logger.debug("Starting log analyzer")
    logger.debug("Arguments: %s", args)

    tracemalloc.start()

    try:
        reader = FileLogReader(args.path)
        analyzer = Analyzer(reader)
        stats = analyzer.analyze()
    except LogAnalyzerError as e:
        logger.error("Analysis failed: %s", e)
        raise SystemExit(1) from e

    logger.info("Completed analyzing file: %s", args.path)

    # --- Memory Stats ----
    current, peak = tracemalloc.get_traced_memory()
    print(f"Current memory: {current / 1024 / 1024:.2f} MB")
    print(f"Peak memory: {peak / 1024 / 1024: .2f} MB")

    # --- Memory snapshot ---
    snapshot = tracemalloc.take_snapshot()
    top_stats = snapshot.statistics("lineno")

    print("Top 10 memory allocations")
    for stat in top_stats[:10]:
        print(stat)

    tracemalloc.stop()

    print(f"Lines: {stats.lines}")
    print(f"Errors: {stats.errors}")
    print(f"Warnings: {stats.warnings}")

    if show_info:
        print(f"Info: {stats.infos}")

    if args.fail_on_warnings and stats.warnings > 0:
        logger.warning("Warnings detected and fail-on-warning is set")
        raise SystemExit(2)

    return 0
