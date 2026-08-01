import json
import os

with open("/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_evaluation_1/results/exp_eval_sol_out.json") as f:
    data = json.load(f)

# Save as eval_out.json, full_eval_out.json, mini_eval_out.json, preview_eval_out.json
base = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_evaluation_1/"

with open(base + "eval_out.json", "w") as f:
    json.dump(data, f, indent=2)

with open(base + "full_eval_out.json", "w") as f:
    json.dump(data, f, indent=2)

with open(base + "mini_eval_out.json", "w") as f:
    json.dump({"evaluation_metrics": {"improvement_percentage": data["evaluation_metrics"]["improvement_percentage"]}, "num_series_evaluated": data["num_series_evaluated"]}, f, indent=2)

with open(base + "preview_eval_out.json", "w") as f:
    json.dump({"summary": data["summary"]}, f, indent=2)

print("Generated all eval JSON files.")
