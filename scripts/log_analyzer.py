from pathlib import Path


def count_errors(log_path: Path) -> int:
    count: int = 0
    with log_path.open("r", encoding="utf-8") as f:
        for line in f:
            if "ERROR" in line:
                count += 1

    return count


def count_warnings(log_path: Path) -> int:
    count: int = 0
    with log_path.open("r", encoding="utf-8") as f:
        for line in f:
            if "WARNING" in line:
                count += 1

    return count


def count_lines(log_path: Path) -> int:
    with log_path.open("r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def main():
    log_file: Path = Path("app.log")

    if not log_file.exists():
        print("Log file not found.")
        return

    total_lines: int = count_lines(log_file)
    errors = count_errors(log_file)
    warnings = count_warnings(log_file)

    print(f"Lines: {total_lines}")
    print(f"Errors: {errors}")
    print(f"Warning: {warnings}")


if __name__ == "__main__":
    main()
