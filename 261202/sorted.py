from operator import itemgetter
from json import dumps

def sort_api_records(records):
    valid_records = [
        record for record in records if record["response_ms"] > 0
    ]
    return sorted(valid_records, key=itemgetter("response_ms"), reverse=True)

print(dumps(sort_api_records(records), indent=4))

print(dumps(sort_api_records([
    {"api": "/users", "response_ms": -1},
    {"api": "/orders", "response_ms": 0},
    {"api": "/products", "response_ms": 200}
]), indent=4))