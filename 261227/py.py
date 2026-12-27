from pathlib import Path
from tempfile import TemporaryDirectory
import csv

def summarize_working_hours(
    input_path: str
) -> dict[str, int]:
    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        result = {}
        for row in reader:
            result[row["employee_id"]] = result.get(row["employee_id"],0) + int(row["hours"])
        return result

with TemporaryDirectory() as tmp:
    src = Path(tmp) / "attendance.csv"

    # Test 1
    src.write_text(
        "employee_id,date,hours\n"
        "E001,2026-12-01,8\n"
        "E002,2026-12-01,7\n"
        "E001,2026-12-02,6\n"
        "E002,2026-12-02,8\n",
        encoding="utf-8"
    )
    print(summarize_working_hours(str(src)))
    # Expected: {'E001': 14, 'E002': 15}

    # Test 2
    src.write_text(
        "employee_id,date,hours\n"
        "E001,2026-12-01,0\n",
        encoding="utf-8"
    )
    print(summarize_working_hours(str(src)))
    # Expected: {'E001': 0}

    # Test 3
    src.write_text(
        "employee_id,date,hours\n",
        encoding="utf-8"
    )
    print(summarize_working_hours(str(src)))
    # Expected: {}