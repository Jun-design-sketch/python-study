from itertools import islice
from typing import Iterable

numbers = [10, 20, 30, 40, 50]
print(list(islice(numbers, 3)))
# [10, 20, 30]
print(list(islice(numbers, 1, 4)))
# [20, 30, 40]
print(list(islice(numbers, 0, 5, 2)))
# [10, 30, 50]

# itertools.islice：iterableの指定範囲から要素を取得する
# 通常のスライスとは異なり、イテレータにも使用できる
# インデックスによる直接アクセスではなく、逐次的に要素を消費する
# 遅延評価により、全データをリスト化する必要がない
def preview_records(
    records: Iterable[dict],
    offset: int,
    limit: int
) -> list[dict]:
    start = offset
    end = offset+limit
    return list(islice(records, start, end))

records = [
    {"id": 1},
    {"id": 2},
    {"id": 3},
    {"id": 4},
    {"id": 5}
]

print(preview_records(iter(records), 1, 2))
# Expected: [{'id': 2}, {'id': 3}]
print(preview_records(iter(records), 3, 10))
# Expected: [{'id': 4}, {'id': 5}]
print(preview_records(iter(records), 10, 2))
# Expected: []
print(preview_records(iter(records), 0, 0))
# Expected: []