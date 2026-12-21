products = [
    {"name": "Book", "price": 100},
    {"name": "Pen", "price": 20},
    {"name": "Bag", "price": 300},
    {"name": "Pencil", "price": 10}
]

result = sorted(products, key=lambda x: x["price"])

for p in result:
    print(p["name"], p["price"])
