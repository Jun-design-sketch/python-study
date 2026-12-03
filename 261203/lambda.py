from json import dumps

def double(i):
    return i * 2
dl = lambda j : j * 2

print(double(2))
print(dl(2))

def sort_inventory(products):
    filtered = [
        product for product in products if product["quantity"] >= 0
    ]
    return sorted(filtered, key=lambda el : el["price"] * el["quantity"], reverse=True)

products = [
    {"id": "P001", "price": 500, "quantity": 3},
    {"id": "P002", "price": 200, "quantity": 10},
    {"id": "P003", "price": 800, "quantity": 1},
    {"id": "P003", "price": 100, "quantity": -1}
]
print(dumps(sort_inventory(products), indent=4))