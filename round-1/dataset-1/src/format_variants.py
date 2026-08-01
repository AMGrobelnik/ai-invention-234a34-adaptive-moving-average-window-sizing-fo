import json

with open("results/full_data_out.json") as f:
    data = json.load(f)

# Generate mini version (first 5 examples) and preview version (first 2 examples)
mini_data = {
    "datasets": [
        {
            "dataset": ds["dataset"],
            "examples": ds["examples"][:5]
        } for ds in data["datasets"]
    ]
}

preview_data = {
    "datasets": [
        {
            "dataset": ds["dataset"],
            "examples": ds["examples"][:2]
        } for ds in data["datasets"]
    ]
}

with open("results/mini_data_out.json", "w") as f:
    json.dump(mini_data, f, indent=2)

with open("results/preview_data_out.json", "w") as f:
    json.dump(preview_data, f, indent=2)

print("Generated mini and preview datasets successfully.")
