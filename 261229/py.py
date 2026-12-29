from datetime import datetime

# dt = datetime.strptime("2026/12/29 09:30", "%Y/%m/%d %H:%M")
# print(dt.year)   # 2026
# print(dt.month)  # 12
# print(dt.day)    # 29
# print(dt.hour)   # 9
# print(dt.minute) # 30

def filter_monthly_logs(
    logs: list[dict],
    year: int,
    month: int
) -> list[dict]:
    l = []
    for log in logs:
        try:
            date = datetime.strptime(log["date"], "%Y-%m-%d")
            if date.year == year and date.month == month:
                l.append(log)
        except ValueError:
            continue
    return l

logs = [
    {"date": "2026-11-30", "message": "Login"},
    {"date": "2026-12-01", "message": "Login"},
    {"date": "2026-12-15", "message": "Error"},
    {"date": "2027-12-01", "message": "Logout"},
    {"date": "invalid", "message": "Unknown"}
]
# Test 1
print(filter_monthly_logs(logs, 2026, 12))
# Expected:
# [
#     {"date": "2026-12-01", "message": "Login"},
#     {"date": "2026-12-15", "message": "Error"}
# ]

# Test 2
print(filter_monthly_logs(logs, 2027, 12))
# Expected:
# [{"date": "2027-12-01", "message": "Logout"}]

# Test 3
print(filter_monthly_logs(logs, 2026, 10))
# Expected: []

# Test 4
print(filter_monthly_logs(
    [{"date": "2026-12-32", "message": "Error"}],
    2026,
    12
))
# Expected: []