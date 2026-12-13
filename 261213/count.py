from collections import Counter
# Counter：要素の出現回数を集計するdictのサブクラス
# most_common(n)：出現回数の多い上位n件をタプルのリストで返す
# sorted()：全要素をソートする
# max()：最大値を持つ要素のみを取得する
# 最大値のみが必要な場合、全要素をソートする必要はない

def summarize_http_status_auto(statuses: list[int]) -> dict:
    counter = Counter(statuses)
    most_common = None
    if len(counter) != 0:
        most_common = counter.most_common(1)[0]
    return {
        "counts": dict(counter),
        "most_common": most_common
    }

def summarize_http_status(statuses: list[int]) -> dict:
    counter = {}
    for status in statuses:
        counter[status] = counter.get(status, 0) + 1
    most_common = sorted(counter.items(), key=lambda x : x[1], reverse=True)
    return {
        "counts": counter,
        "most_common": most_common[0] if most_common else None
    }


statuses = [200, 500, 200, 404, 200, 500]
print(summarize_http_status(statuses))
# Expected:
# {
#     "counts": {200: 3, 500: 2, 404: 1},
#     "most_common": (200, 3)
# }