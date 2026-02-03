from pathlib import Path


def analyze_log(log_path: Path, tokens: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {token: 0 for token in tokens}
    counts["LINES"] = 0

    with log_path.open("r", encoding="utf-8") as f:
        for line in f:
            counts["LINES"] += 1
            for token in tokens:
                if token in line:
                    counts[token] += 1

    return counts
