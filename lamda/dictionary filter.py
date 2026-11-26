# 4. From a list of inventory dictionaries [{"item": "Pen", "stock": 12}, {"item": "Book", "stock": 0}, {"item": "Bag", "stock": 5}],
# keep only items where stock > 0.
new = [{"item": "Pen", "stock": 12}, {
    "item": "Book", "stock": 0}, {"item": "Bag", "stock": 5}]
name = list(filter(lambda x: x["stock"] > 0, new))
print(name)
