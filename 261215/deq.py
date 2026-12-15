from collections import deque
q = deque([10, 20, 30])
# from queue: double-ended queue
q.append(40)
q.pop() # right
q.appendleft(5)
q.popleft() # left

def get_recent_logs_1(logs: list[str], limit: int) -> list[str]:
    q = deque(logs)
    if limit == 0:
        return []
    while len(q) > limit:
        q.popleft()
    return list(q)

def get_recent_logs_2(logs: list[str], limit: int) -> list[str]:
    q = deque()
    for log in logs:
        q.append(log)
        if len(q) > limit:
            q.popleft()
    return list(q)

def get_recent_logs(logs: list[str], limit: int) -> list[str]:
    return list(deque(logs, maxlen=limit))

# Test 1
logs = [
    "INFO Server started",
    "INFO User login",
    "WARN Slow response",
    "ERROR Timeout",
    "INFO Retry"
]
print(get_recent_logs(logs, 3))
# Expected:
# [
#     "WARN Slow response",
#     "ERROR Timeout",
#     "INFO Retry"
# ]
# Test 2
print(get_recent_logs(["A", "B"], 5))
# Expected: ["A", "B"]
# Test 3
print(get_recent_logs(["A", "B", "C"], 0))
# Expected: []
# Test 4
print(get_recent_logs([], 3))
# Expected: []