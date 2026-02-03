class LogAnalyzerError(Exception):
    """Base exception for log analyzer."""


class LogFileNotFoundError(LogAnalyzerError):
    """Raised when the log file does not exist."""


class LogReadError(LogAnalyzerError):
    """Raised when the log file cannot be read."""


class EmptyLogError(Exception):
    pass
