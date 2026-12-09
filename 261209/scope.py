# Scope: Local > Enclosing > Global > Built-in
# name = "Global"
# def print_name():
#     name = "Local"
#     print(name)
# print_name()  # Local
# print(name)   # Global

# count = 0
# def increment():
#     global count # 関数内部で全域宣言
#     count += 1
# increment()
# print(count)  # 1

error_count = 0
def count_error_logs(logs: list[str]) -> int:
    error_count = 0
    for log in logs:
        if log.startswith("ERROR"):
            error_count += 1  # 割り当てがあると、localで探し失敗する
    return error_count
print(count_error_logs([
    "INFO: Server started",
    "ERROR: Connection failed",
    "WARN: High memory usage",
    "ERROR: Timeout"
]))
# Expected: 2

# global変数を使うには明示的に書かねばならない
count = 10
def example():
    global count
    count += 1
example()
print(count)  # 11

# Mutable Objectはglobalなしでも可能
data = [1, 2, 3]
def example():
    data.append(4)
example()
print(data)  # [1, 2, 3, 4]