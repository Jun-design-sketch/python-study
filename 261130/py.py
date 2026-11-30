# fruits = ["apple", "banana", "orange"]
# for index, fruit in enumerate(fruits):
#     print(index, fruit)

def find_invalid_rows(rows):
    arr = []
    for index, row in enumerate(rows, start=1):
        product_code, city = row.split(",")
        condition = not product_code.strip() or not city.strip()
        if(condition):
            line = index
            content = row
            element = {"line":line, "content":content}
            arr.append(element)
    return arr

rows = [
    "A001,Tokyo",
    "A002,",
    ",Osaka",
    "A004,Nagoya"
]
print(find_invalid_rows(rows))