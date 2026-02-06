import logging

from log_analyzer.errors import EmptyLogError, LogAnalyzerError
from log_analyzer.models import LogStats
from log_analyzer.readers import FileLogReader

logger = logging.getLogger(__name__)


class Analyzer:
    def __init__(self, reader: FileLogReader):
        self.reader = reader

    def analyze(self) -> LogStats:
        logger.debug("Starting analysis")

        lines = 0
        errors = 0
        warnings = 0
        infos = 0

        for line in self.reader.read_lines():
            lines += 1

            level = line.split(" ", 1)[0]
            if "ERROR" in level:
                errors += 1
            elif "WARNING" in level:
                warnings += 1
            elif "INFO" in level:
                infos += 1

        if lines == 0:
            logger.error("Log file is empty")
            raise EmptyLogError("Log file is empty")

        logger.debug(
            "Finished analysis: lines=%d, errors=%d, warnings=%d, info=%d",
            lines,
            errors,
            warnings,
            infos,
        )

        return LogStats(lines=lines, errors=errors, warnings=warnings, infos=infos)


class InvalidLogFormatError(LogAnalyzerError):
    pass
