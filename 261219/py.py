from itertools import groupby

# numbers = [1, 1, 2, 2, 3, 1, 1]
# for key, group in groupby(numbers):
#     print(key, list(group))
# words = ["apple", "ant", "banana", "book"]
# for key, group in groupby(words, key=lambda x: x[0]):
#     print(key, list(group))

# 一つの状態がどれほど持続されたか
def summarize_status_changes(
    statuses: list[str]
) -> list[dict]:
    result = []
    for key, group in groupby(statuses):
        each = {"status":key, "count":len(list(group))}
        result.append(each)
    return result

print(summarize_status_changes([
    "UP", "UP", "DOWN", "DOWN", "UP"
]))
# Expected:
# [
#     {"status": "UP", "count": 2},
#     {"status": "DOWN", "count": 2},
#     {"status": "UP", "count": 1}
# ]
print(summarize_status_changes([
    "UP", "UP", "UP"
]))
# Expected:
# [{"status": "UP", "count": 3}]
print(summarize_status_changes([
    "UP", "DOWN", "UP"
]))
# Expected:
# [
#     {"status": "UP", "count": 1},
#     {"status": "DOWN", "count": 1},
#     {"status": "UP", "count": 1}
# ]
print(summarize_status_changes([]))
# Expected: []