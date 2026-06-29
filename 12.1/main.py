import os
import json

file = "products.json"

with open(file, "r", encoding = "utf-8") as file:
    data = json.load(file)
list = data["products"]

for product in list:
    print(f"Название: {product["name"]}")
    print(f"Цена: {product["price"]}")
    print(f"Вес: {product["weight"]}")

    if product["available"]:
        print("В наличии")
    else:
        print("Hет в наличии!")

    print()