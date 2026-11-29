def summarize_stock(records):
    summary = {}
    for product_id, value in records:
        if(value > 0):
            summary[id] = summary.get(product_id, 0) + value
    return summary

print(summarize_stock([
    ("A001", 10),
    ("B002", 5),
    ("A001", 3),
    ("C003", 8)
]))
# {"A001": 13, "B002": 5, "C003": 8}

print(summarize_stock([
    ("A001", 10),
    ("A001", -3),
    ("B002", 0),
    ("C003", 7)
]))
# {"A001": 10, "C003": 7}

print(summarize_stock([]))
# {}