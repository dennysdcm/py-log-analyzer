from pathlib import Path

from app.analyzer import analyze_log


def main() -> None:
    log_file: Path = Path("app.log")
    tokens = ["ERROR", "WARNING", "INFO"]

    if not log_file.exists():
        print("Log file not found.")
        return

    result = analyze_log(log_file, tokens)

    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
