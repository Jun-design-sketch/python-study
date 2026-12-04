import json

records = [
    {"api": "/users", "response_ms": 120},
    {"api": "/orders", "response_ms": 850},
    {"api": "/products", "response_ms": 500},
    {"api": "/payments", "response_ms": 1200}
]
def find_slow_requests(records, threshold=500, descending=True):
    valid_records = [
        record for record in records if record["response_ms"] >= threshold and record["response_ms"] >= 0
    ]
    sorted_record = sorted(valid_records, key=lambda el : el["response_ms"], reverse=descending)
    return sorted_record

print(json.dumps(find_slow_requests([
    {"api": "/users", "response_ms": -1},
    {"api": "/orders", "response_ms": 0},
    {"api": "/products", "response_ms": 100},
    {"api": "/admin", "response_ms": 999}
], threshold=0), indent=4, default=str))