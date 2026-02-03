from pathlib import Path

def count_errors(log_path: Path) -> int:
    count = 0
    with log_path.open("r", encoding="utf-8") as f:
        for line in f:
            if "ERROR" in line:
                count += 1

    return count

def main():
    log_file = Path("app.log")

    if not log_file.exists():
        print("Log file not found.")
        return
    
    errors = count_errors(log_file)
    print(f"Total erros: {errors}")

if __name__ == "__main__":
    main()
