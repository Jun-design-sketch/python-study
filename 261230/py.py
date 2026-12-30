from datetime import datetime
# dt = datetime(2026, 12, 30, 9, 30)
# print(dt.strftime("%Y/%m/%d"))
# 2026/12/30
# print(dt.strftime("%H:%M"))
# 09:30
# print(dt.strftime("%Y%m%d"))
# 20261230

def normalize_log_dates(
    logs: list[dict]
) -> list[dict]:
    result = []
    for log in logs:
        try:
            date = datetime.strptime(log["date"], "%Y/%m/%d")
        except ValueError:
            continue
        result.append({**log, "date" : date.strftime("%Y-%m-%d")}) # shallow copy
    return result


logs = [
    {"date": "2026/12/01", "message": "Login"},
    {"date": "2026/12/15", "message": "Error"},
    {"date": "invalid", "message": "Unknown"}
]

# Test 1
print(normalize_log_dates([
    {"date": "2026/12/01", "message": "Login"}
]))
# Expected:
# [{"date": "2026-12-01", "message": "Login"}]

# Test 2
print(normalize_log_dates([
    {"date": "invalid", "message": "Unknown"},
    {"date": "2026/12/15", "message": "Error"}
]))
# Expected:
# [{"date": "2026-12-15", "message": "Error"}]

# Test 3
print(normalize_log_dates([
    {"date": "2026/02/30", "message": "Login"}
]))
# Expected: []

# Test 4
print(normalize_log_dates([]))
# Expected: []