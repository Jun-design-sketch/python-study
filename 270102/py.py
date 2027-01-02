import re

text = "Order 123, Order 456, Order 789"
print(re.findall(r"\d+", text)) # ['123', '456', '789']
print(re.findall(r"\d+", "No orders")) # []

def extract_request_ids(
    logs: list[str]
) -> list[str]:
    result = []
    valid = set()
    for log in logs:
        cands = re.findall(r"REQ-[A-Z0-9]{4}(?![A-Za-z0-9])", log)
        for cand in cands:
            if cand not in valid:
                result.append(cand)
                valid.add(cand)
    return result

# list(dict.fromkeys(values))でも良かったと

logs = [
    "Started REQ-A123, completed REQ-B456",
    "System restarted",
    "Retry REQ-A123",
    "Failed REQ-C789, cancelled REQ-D012"
]

# Test 1:
print(extract_request_ids(logs))
# ['REQ-A123', 'REQ-B456', 'REQ-C789', 'REQ-D012']

# Test 2:
print(extract_request_ids([
    "REQ-AB",
    "REQ-ab12",
    "REQ-A1234",
    "REQ-1234"
]))
# ['REQ-1234']

# Test 3:
print(extract_request_ids([
    "REQ-Z999 REQ-A111",
    "REQ-Z999 REQ-B222"
]))
# ['REQ-Z999', 'REQ-A111', 'REQ-B222']

# Test 4:
print(extract_request_ids([]))
# []