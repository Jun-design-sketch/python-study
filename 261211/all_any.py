def can_deploy_1(checks: list[dict]) -> bool:
    if len(checks) == 0:
        return False
    filtered = [check for check in checks if check["status"] == "SUCCESS"]
    return len(checks) == len(filtered)

# 短絡評価（Short-circuit evaluation）
# 評価結果が確定した時点で、残りの要素の評価を打ち切る。
# all(): 一つでもFalseなら、その時点でFalseを返す
# any(): 一つでもTrueなら、その時点でTrueを返す
# Java Stream APIのallMatch()、anyMatch()も同様
# 時間計算量：最良 O(1)、最悪 O(N)

# ジェネレータ式（Generator expression）
# 要素を一度に生成せず、必要に応じて一つずつ生成する。
# 中間リストの生成が不要であり、短絡評価と組み合わせることで不要な演算やメモリ消費を抑えられる
def can_deploy_2(checks: list[dict]) -> bool:
    if len(checks) == 0:
        return False
    return all(
        check["status"] == "SUCCESS"
        for check in checks
    )

print(can_deploy_2([
    {"name": "unit_test", "status": "SUCCESS"},
    {"name": "build", "status": "SUCCESS"},
    {"name": "security_scan", "status": "SUCCESS"}
]))
# Expected: True
print(can_deploy_2([
    {"name": "unit_test", "status": "SUCCESS"},
    {"name": "build", "status": "FAILED"}
]))
# Expected: False
print(can_deploy_2([
    {"name": "unit_test", "status": "SUCCESS"},
    {"name": "build", "status": "PENDING"}
]))
# Expected: False
print(can_deploy_2([]))
# Expected: False