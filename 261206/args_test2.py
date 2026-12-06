def merge_error_logs_1(*args):
    print(args)
    s = set()
    for arg in args:
        for el in arg:
            s.add(el)
    return list(s)

def merge_error_logs(*args):
    l = []
    for arg in args:
        for el in arg:
            if el not in l:
                l.append(el)
    return l

server_a = ["TIMEOUT", "DB_ERROR"]
server_b = ["AUTH_ERROR", "TIMEOUT"] 
server_c = ["DB_ERROR", "NETWORK_ERROR"]
print(merge_error_logs(server_a, server_b, server_c))
# ["TIMEOUT", "DB_ERROR", "AUTH_ERROR", "NETWORK_ERROR"]

def merge_error_logs_s_l(*args):
    result = []
    seen = set()

    for logs in args:
        for log in logs:
            if log not in seen: # [in] List(Array) > O(n), Set(HashTable) > O(1)
                seen.add(log)
                result.append(log)
    return result

def merge_error_logs_dk(*args):
    return list(dict.fromkeys( # dictionary preserves insertion order and does not allow duplicate keys
        log for logs in args for log in logs
    ))