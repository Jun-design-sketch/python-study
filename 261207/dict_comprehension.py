def filter_slow_apis(
    response_times: dict[str, int],
    threshold: int
) -> dict[str, int]:
    return {
        key : value for key, value in response_times.items() if value >= threshold
    }

# Test 1
print(filter_slow_apis({
    "/users": 120,
    "/orders": 850,
    "/products": 300,
    "/reports": 1200
}, 500))
# Expected:
# {'/orders': 850, '/reports': 1200}

# Test 2
print(filter_slow_apis({
    "/users": 100,
    "/orders": 500
}, 500))
# Expected:
# {'/orders': 500}

# Test 3
print(filter_slow_apis({
    "/users": 100,
    "/orders": 200
}, 500))
# Expected:
# {}

# Test 4
print(filter_slow_apis({}, 500))
# Expected:
# {}

# List comprehension
# [value for value in data if condition]
# Set comprehension
# {value for value in data if condition}
# Dict comprehension
# {key: value for key, value in data.items() if condition}