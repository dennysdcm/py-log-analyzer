from dataclasses import dataclass


@dataclass(frozen=True)
class LogStats:
    lines: int
    errors: int
    warnings: int
    infos: int
