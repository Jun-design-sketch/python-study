import csv
from pathlib import Path
from tempfile import TemporaryDirectory

def export_working_hours(
    output_path: str,
    working_hours: dict[str, int]
) -> None:
    # filednamesと紐づくようkeyを与える
    d = [{"employee_id" : a, "total_hours" : b} for (a, b) in working_hours.items()]
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["employee_id", "total_hours"])
        writer.writeheader()
        writer.writerows(d)

with TemporaryDirectory() as tmp:
    dst = Path(tmp) / "summary.csv"

    # Test 1
    export_working_hours(str(dst), {
        "E001": 14,
        "E002": 15
    })
    print(dst.read_text(encoding="utf-8"))

    # Expected:
    # employee_id,total_hours
    # E001,14
    # E002,15

    # Test 2
    export_working_hours(str(dst), {"E003": 0})
    print(dst.read_text(encoding="utf-8"))

    # Expected:
    # employee_id,total_hours
    # E003,0

    # Test 3
    export_working_hours(str(dst), {})
    print(dst.read_text(encoding="utf-8"))

    # Expected:
    # employee_id,total_hours