
from app.errors import LogAnalyzerError
from app.models import LogStats
from app.readers import FileLogReader


class Analyzer:
    def __init__(self, reader: FileLogReader):
        self.reader = reader

    def analyze(self) -> LogStats:
        lines = 0
        errors = 0
        warnings = 0
        infos = 0

        for line in self.reader.read_lines():
            if not line:
                raise InvalidLogFormatError("Empty line in log")
            lines += 1
            if "ERROR" in line:
                errors += 1
            if "WARNING" in line:
                warnings += 1
            if "INFO" in line:
                infos += 1

        if lines == 0:
            raise EmptyLogError("Log file is empty")

        return LogStats(lines=lines, errors=errors, warnings=warnings, infos=infos)


class InvalidLogFormatError(LogAnalyzerError):
    pass


class EmptyLogError(Exception):
    pass
