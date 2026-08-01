import json
import os

ws = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_experiment_1"
with open(os.path.join(ws, "method_out.json"), "r") as f:
    data = json.load(f)

# full
with open(os.path.join(ws, "full_method_out.json"), "w") as f:
    json.dump(data, f, indent=2)

# mini (keep datasets, but slice examples to 5)
mini_data = {
    "datasets": [
        {
            "dataset": ds["dataset"],
            "examples": ds["examples"][:5]
        }
        for ds in data.get("datasets", [])
    ]
}
with open(os.path.join(ws, "mini_method_out.json"), "w") as f:
    json.dump(mini_data, f, indent=2)

# preview (keep datasets, but slice examples to 1)
preview_data = {
    "datasets": [
        {
            "dataset": ds["dataset"],
            "examples": ds["examples"][:1]
        }
        for ds in data.get("datasets", [])
    ]
}
with open(os.path.join(ws, "preview_method_out.json"), "w") as f:
    json.dump(preview_data, f, indent=2)

print("Generated full, mini, preview JSONs with datasets structure.")
