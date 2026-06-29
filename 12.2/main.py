import os
import json

file_name = "products.json"

with open(file_name, "r", encoding = "utf-8") as file:
    data = json.load(file)
list = data["products"]

print("Добавьте свой продукт:")
new = {"name": input("Название: "),
       "price": int(input("Цена: ")),
       "available": input("в наличии? "),
       "weight": int(input("Вес: "))}

list.append(new)

with open(file_name, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

for product in list:
    print(f"Название: {product["name"]}")
    print(f"Цена: {product["price"]}")
    print(f"Вес: {product["weight"]}")

    if product["available"]:
        print("В наличии")
    else:
        print("Hет в наличии!")

    print()