import re

text = "Order number: 12345"
match = re.search(r"\d+", text)
print(match.group())  # 12345
match = re.search(r"\d+", "Hello")
print(match)  # None

def extract_error_codes(
    logs: list[str]
) -> list[str]:
    result = []
    for log in logs:
        try:
            regex = re.search(r"ERR-\d{3}(?!\d)", log).group()
        except AttributeError:
            continue
        result.append(regex)
    return result

logs = [
    "Database connection failed: ERR-101",
    "Login successful",
    "Request timeout: ERR-503",
    "Invalid parameter: ERR-400",
    "System restarted"
]

# Test 1
print(extract_error_codes(logs))
# ['ERR-101', 'ERR-503', 'ERR-400']

# Test 2
print(extract_error_codes([
    "ERR-AB1",
    "ERR-12",
    "ERR-404"
]))
# ['ERR-404']

# Test 3
print(extract_error_codes([
    "ERR-101 ERR-202",
    "ERR-101"
]))
# ['ERR-101', 'ERR-101']

# Test 4
print(extract_error_codes([]))
# []