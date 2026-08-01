import numpy as np
import json
import os
from scipy import stats

def main():
    dataset_path = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/synthetic_time_series.json"
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"Dataset not found at {dataset_path}")
        
    with open(dataset_path, "r") as f:
        data = json.load(f)
        
    ma_mse_list = []
    naive_mse_list = []
    
    examples = []
    for item in data:
        s = np.array(item["series"])
        half = len(s) // 2
        train, test = s[:half], s[half:]
        
        naive_pred = float(train[-1])
        naive_mse = float(np.mean((test - naive_pred) ** 2))
        naive_mse_list.append(naive_mse)
        
        ma_pred = float(np.mean(train[-3:]))
        ma_mse = float(np.mean((test - ma_pred) ** 2))
        ma_mse_list.append(ma_mse)
        
        ex = {
            "input": f"Series ID: {item.get('id', 'unknown')} (length {len(s)})",
            "output": f"Actual test mean: {float(np.mean(test)):.4f}",
            "metadata_fold": 0,
            "predict_naive": str(naive_pred),
            "predict_moving_average": str(ma_pred),
            "eval_naive_mse": naive_mse,
            "eval_moving_average_mse": ma_mse
        }
        examples.append(ex)
        
    naive_arr = np.array(naive_mse_list)
    ma_arr = np.array(ma_mse_list)
    
    mean_naive = float(np.mean(naive_arr))
    mean_ma = float(np.mean(ma_arr))
    improvement_pct = float((mean_naive - mean_ma) / mean_naive * 100) if mean_naive > 0 else 0.0
    
    metrics_agg = {
        "mean_naive_mse": mean_naive,
        "mean_moving_average_mse": mean_ma,
        "improvement_percentage": improvement_pct
    }
    
    datasets_group = [
        {
            "dataset": "synthetic_time_series",
            "examples": examples
        }
    ]
    
    results = {
        "metrics_agg": metrics_agg,
        "datasets": datasets_group
    }
    
    os.makedirs("/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_evaluation_1/results", exist_ok=True)
    out_path = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_evaluation_1/results/exp_eval_sol_out.json"
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
        
    base = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_evaluation_1/"
    for fname in ["eval_out.json", "full_eval_out.json"]:
        with open(base + fname, "w") as f:
            json.dump(results, f, indent=2)
            
    mini_results = {
        "metrics_agg": metrics_agg,
        "datasets": [
            {
                "dataset": "synthetic_time_series",
                "examples": examples[:5]
            }
        ]
    }
    with open(base + "mini_eval_out.json", "w") as f:
        json.dump(mini_results, f, indent=2)
        
    preview_results = {
        "metrics_agg": metrics_agg,
        "datasets": [
            {
                "dataset": "synthetic_time_series",
                "examples": examples[:1]
            }
        ]
    }
    with open(base + "preview_eval_out.json", "w") as f:
        json.dump(preview_results, f, indent=2)
        
    print("Evaluation re-executed successfully conforming to required schema.")

if __name__ == "__main__":
    main()
