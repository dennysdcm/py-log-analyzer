import argparse
import logging
import os
from pathlib import Path

from log_analyzer.analyzer import Analyzer
from log_analyzer.errors import LogAnalyzerError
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
    parser = argparse.ArgumentParser(description="Streaming log analyzer")

    parser.add_argument("path", type=Path, help="Path to the log file to analyze")

    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="Increase verbosity (-v = INFO, -vv = DEBUG)",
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


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    configure_logging(args.verbose)
    logger = logging.getLogger("log_analyzer.cli")

    show_info_env = os.getenv("LOG_ANALYZER_SHOW_INFO")

    if show_info_env is not None:
        show_info = show_info_env.lower() in ("1", "true", "yes", "on")
    else:
        show_info = args.show_info

    logger.debug("Starting log analyzer")
    logger.debug("Arguments: %s", args)

    try:
        reader = FileLogReader(args.path)
        analyzer = Analyzer(reader)
        stats = analyzer.analyze()
    except LogAnalyzerError as e:
        logger.error("Analysis failed: %s", e)
        raise SystemExit(1) from e

    print(f"Lines: {stats.lines}")
    print(f"Errors: {stats.errors}")
    print(f"Warnings: {stats.warnings}")

    if show_info:
        print(f"Info: {stats.infos}")

    if args.fail_on_warnings and stats.warnings > 0:
        logger.warning("Warnings detected and fail-on-warning is set")
        raise SystemExit(2)
