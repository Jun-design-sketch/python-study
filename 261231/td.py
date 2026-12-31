from datetime import datetime, timedelta

# dt = datetime(2026, 12, 31)
# print(dt + timedelta(days=1)) # 2027-01-01 00:00:00
# print(dt - timedelta(days=7)) # 2026-12-24 00:00:00
# start = datetime(2026, 12, 1)
# end = datetime(2026, 12, 10)
# diff = end - start
# print(type(diff))
# print(diff.days)             # 9
# print(diff.total_seconds())  # 777600.0

def find_inactive_users(
    users: list[dict],
    reference_date: str,
    days: int = 30
) -> list[str]:
    result = []
    rd = datetime.strptime(reference_date, "%Y-%m-%d")
    cut_off = rd - timedelta(days=days)
    
    for user in users:
        try:
            dt = datetime.strptime(user["last_login"], "%Y-%m-%d")
        except ValueError:
            continue;
        if(cut_off >= dt):
            result.append(user["id"])
    return result

users = [
    {"id": "U001", "last_login": "2026-11-20"},
    {"id": "U002", "last_login": "2026-12-25"},
    {"id": "U003", "last_login": "2026-12-01"},
    {"id": "U004", "last_login": "invalid"}
]

# Test 1
print(find_inactive_users(users, "2026-12-31"))
# ['U001', 'U003']

# Test 2
print(find_inactive_users(users, "2026-12-31", 7))
# ['U001', 'U003']

# Test 3
print(find_inactive_users(users, "2026-12-31", 6))
# ['U001', 'U002', 'U003']

# Test 4
print(find_inactive_users([], "2026-12-31"))
# []