from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter

# read_text() — 全体読み込み
# open() + loop - 一行ずつ読み込み

def count_log_levels(
    input_path: str
) -> dict[str, int]:
    result = {
        "INFO": 0,
        "WARN": 0,
        "ERROR": 0
    }
    with open(input_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("INFO"): result["INFO"] += 1
            elif line.startswith("WARN"): result["WARN"] += 1
            elif line.startswith("ERROR"): result["ERROR"] += 1
    return result

with TemporaryDirectory() as tmp:
    src = Path(tmp) / "server.log"

    # Test 1
    src.write_text(
        "INFO Server started\n"
        "ERROR Connection failed\n"
        "WARN High memory usage\n"
        "ERROR Request timeout",
        encoding="utf-8"
    )
    print(count_log_levels(str(src)))
    # Expected:
    # {'INFO': 1, 'WARN': 1, 'ERROR': 2}

    # Test 2
    src.write_text(
        "DEBUG Loading config\n"
        "\n"
        "INFO Server started",
        encoding="utf-8"
    )
    print(count_log_levels(str(src)))
    # Expected:
    # {'INFO': 1, 'WARN': 0, 'ERROR': 0}

    # Test 3
    src.write_text("", encoding="utf-8")
    print(count_log_levels(str(src)))
    # Expected:
    # {'INFO': 0, 'WARN': 0, 'ERROR': 0}