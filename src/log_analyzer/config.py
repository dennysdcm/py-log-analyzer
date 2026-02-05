from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    path: Path
    show_info: bool
    fail_on_warnings: bool
