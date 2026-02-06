import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    path: Path
    show_info: bool
    fail_on_warnings: bool


@dataclass(frozen=True)
class Settings:
    debug: bool
    input_path: str


def load_settings() -> Settings:
    debug = os.getenv("DEBUG", "false").lower() == "true"
    input_path = os.getenv("INPUT_PATH", "logs/app.log")

    return Settings(debug=debug, input_path=input_path)
