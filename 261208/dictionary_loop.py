# List comprehension
# [value for value in data if condition]
# Set comprehension
# {value for value in data if condition}
# Dict comprehension
# {key: value for key, value in data.items() if condition}

def extract_active_users(users: list[dict]) -> dict[int, str]:
    # for user in users:
        # print(user)
        # print(user.get("id"))
        # for id, name, active in user:
        #     print(id, name, active)
    active_users = { user.get("id") : user.get("name") for user in users if user.get("active") is True }
    return active_users

# Test 1
print(extract_active_users([
    {"id": 101, "name": "A", "active": True},
    {"id": 102, "name": "B", "active": False},
    {"id": 103, "name": "C", "active": True}
]))
# Test 2
print(extract_active_users([
    {"id": 101, "name": "A", "active": False}
]))
# Test 3
print(extract_active_users([
    {"id": 101, "name": "A", "active": True},
    {"id": 102, "name": "A", "active": True}
]))
# Test 4
print(extract_active_users([]))