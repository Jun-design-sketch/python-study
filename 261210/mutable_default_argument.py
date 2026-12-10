def greet(name: str = "Guest") -> str:
    return f"Hello, {name}"
# print(greet())       # Hello, Guest
# print(greet("Jun"))  # Hello, Jun

def inspect_object(data: list = []):
    print(id(data))
# inspect_object()
# inspect_object()
# inspect_object()

def build_request_headers(token: str, headers: dict[str, str] = {}) -> dict[str, str]:
    local_headers = headers.copy()
    local_headers["Authorization"] = f"Bearer {token}"
    return local_headers

print(build_request_headers("abc"))
# Expected:
# {'Authorization': 'Bearer abc'}

print(build_request_headers(
    "abc",
    {"Content-Type": "application/json"}
))
# Expected:
# {'Content-Type': 'application/json',
#  'Authorization': 'Bearer abc'}

first = build_request_headers("abc")
second = build_request_headers("xyz")
print(first)
print(second)
# Expected:
# {'Authorization': 'Bearer abc'}
# {'Authorization': 'Bearer xyz'}

original = {"Accept": "application/json"}
result = build_request_headers("abc", original)
print(original)
print(result)
# Expected:
# {'Accept': 'application/json'}
# {'Accept': 'application/json',
#  'Authorization': 'Bearer abc'}