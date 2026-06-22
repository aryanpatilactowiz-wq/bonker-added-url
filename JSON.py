import json

with open("bonkeraddurl.json", "r", encoding="utf-8") as f:
    data = json.load(f)

base_url = "https://www.bonkerscorner.com/products/"

for product in data["products"]:
    product_url = base_url + product["handle"]

    for variant in product["variants"]:
        variant["url"] = f"{product_url}?variant={variant['id']}"

with open("bonkeraddurl.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("Variant URLs added successfully")