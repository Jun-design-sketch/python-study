from itertools import chain
# itertools.chain

def collect_error_logs_1(
    server_a: list[str],
    server_b: list[str],
    server_c: list[str]
) -> list[str]:
    original_logs = chain(server_a, server_b, server_c)
    filtered_logs = [log for log in original_logs if log.startswith("ERROR")]
    return filtered_logs

def collect_error_logs(
    server_a: list[str],
    server_b: list[str],
    server_c: list[str]
) -> list[str]:
    # for log in server_a + server_b + server_c = 中間リストを生成
    # for chain(...) = 遅延評価（Lazy evaluation）
    return [log for log in chain(server_a, server_b, server_c) if log.startswith("ERROR")]

server_a = [
    "INFO Started",
    "ERROR Connection failed"
]
server_b = [
    "WARN Slow response",
    "ERROR Timeout"
]
server_c = [
    "INFO Completed",
    "ERROR Invalid request"
]
print(collect_error_logs(server_a, server_b, server_c))
# Expected:
# [
#     "ERROR Connection failed",
#     "ERROR Timeout",
#     "ERROR Invalid request"
# ]