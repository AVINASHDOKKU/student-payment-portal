
import json

def load_pricing(pricing_type):
    file_path = f"data/{pricing_type.lower()}_prices.json"
    with open(file_path, "r") as f:
        return json.load(f)
