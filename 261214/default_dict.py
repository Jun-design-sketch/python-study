from collections import defaultdict
from json import dumps
# data = defaultdict(list)
# print(data["a"]) # []
# print(dict(data)) # {'a': []}

# defaultdict：dictのサブクラス
# 存在しないキーにアクセスすると、デフォルト値を生成して格納
# キーの存在確認と初期化処理を省略でき、データのグルーピングに便利

def group_employees(employees: list[dict]) -> dict:
    data = defaultdict(list)
    for employee in employees:
        data[employee["department"]].append(employee["name"])
    return dict(data)

def group_employees_without_default(employees: list[dict]) -> dict:
    data = {}
    for employee in employees:
        department = employee["department"]
        if department not in data: # ここ
            data[department] = []
        data[department].append(employee["name"])
    return data

employees = [
    {"name": "Alice", "department": "Engineering"},
    {"name": "Bob", "department": "Sales"},
    {"name": "Charlie", "department": "Engineering"},
    {"name": "David", "department": "Sales"}
]
print(dumps(group_employees(employees), indent=4, default=str))
# Expected:
# {
#     "Engineering": ["Alice", "Charlie"],
#     "Sales": ["Bob", "David"]
# }