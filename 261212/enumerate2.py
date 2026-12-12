from json import dumps

def find_error_lines(logs: list[str]) -> list[dict]:
    result = []
    for idx, content in enumerate(logs, start=1):
        # if content.split(" ")[0] == "ERROR":
        if content.startswith("ERROR"):
            log = {
                "line": idx,
                "message": content
            }
            result.append(log)
    return result

def find_error_lines_comp(logs: list[str]) -> list[dict]:
    return [
        {"line": idx, "message": content}
        for idx, content in enumerate(logs, start=1)
        if content.startswith("ERROR")
    ]

# Test 1
logs = [
    "INFO Server started",
    "ERROR Connection failed",
    "WARN Slow response",
    "ERROR Request timeout"
]
print(dumps(find_error_lines(logs), indent=4, default=str))
# Expected:
# [
#     {"line": 2, "message": "ERROR Connection failed"},
#     {"line": 4, "message": "ERROR Request timeout"}
# ]