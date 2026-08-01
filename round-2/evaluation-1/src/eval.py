import json
import numpy as np
from scipy import stats
import os

def parse_float(s):
    if isinstance(s, (float, int)):
        return float(s)
    try:
        parts = s.split(":")
        return float(parts[-1].strip())
    except Exception as e:
        raise ValueError(f"Could not parse float from string: {s}") from e

def main():
    dep_path = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/method_out.json"
    with open(dep_path, "r") as f:
        data = json.load(f)
        
    actuals = []
    ma_preds = []
    naive_preds = []
    examples_out = []
    
    for dataset in data.get("datasets", []):
        ds_name = dataset.get("dataset", "synthetic_time_series_v1")
        for ex in dataset.get("examples", []):
            act = parse_float(ex["output"])
            mapred = parse_float(ex["predict_moving_average"])
            npred = parse_float(ex["predict_naive"])
            
            actuals.append(act)
            ma_preds.append(mapred)
            naive_preds.append(npred)
            
            ma_err = abs(mapred - act)
            naive_err = abs(npred - act)
            
            ex_out = {
                "input": ex["input"],
                "output": ex["output"],
                "metadata_time_index": ex.get("metadata_time_index", 0),
                "predict_moving_average": ex["predict_moving_average"],
                "predict_naive": ex["predict_naive"],
                "eval_moving_average_mae": float(ma_err),
                "eval_naive_mae": float(naive_err)
            }
            examples_out.append(ex_out)
            
    actuals = np.array(actuals)
    ma_preds = np.array(ma_preds)
    naive_preds = np.array(naive_preds)
    
    ma_errors = ma_preds - actuals
    naive_errors = naive_preds - actuals
    
    ma_mse = float(np.mean(ma_errors ** 2))
    naive_mse = float(np.mean(naive_errors ** 2))
    
    ma_rmse = float(np.sqrt(ma_mse))
    naive_rmse = float(np.sqrt(naive_mse))
    
    ma_mae = float(np.mean(np.abs(ma_errors)))
    naive_mae = float(np.mean(np.abs(naive_errors)))
    
    ma_sq_err = ma_errors ** 2
    naive_sq_err = naive_errors ** 2
    t_stat, p_value_t = stats.ttest_rel(ma_sq_err, naive_sq_err)
    try:
        w_stat, p_value_w = stats.wilcoxon(ma_sq_err - naive_sq_err)
    except Exception:
        p_value_w = 1.0
        
    metrics_agg = {
        "moving_average_MSE": ma_mse,
        "moving_average_RMSE": ma_rmse,
        "moving_average_MAE": ma_mae,
        "naive_MSE": naive_mse,
        "naive_RMSE": naive_rmse,
        "naive_MAE": naive_mae,
        "paired_t_test_p_value": float(p_value_t),
        "wilcoxon_signed_rank_p_value": float(p_value_w)
    }
    
    evaluation_results = {
        "metrics_agg": metrics_agg,
        "datasets": [
            {
                "dataset": "synthetic_time_series_v1",
                "examples": examples_out
            }
        ]
    }
    
    out_dir = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1"
    os.makedirs(out_dir, exist_ok=True)
    
    full_out_path = os.path.join(out_dir, "full_eval_out.json")
    with open(full_out_path, "w") as f:
        json.dump(evaluation_results, f, indent=2)
        
    mini_evaluation_results = {
        "metrics_agg": metrics_agg,
        "datasets": [
            {
                "dataset": "synthetic_time_series_v1",
                "examples": examples_out[:3]
            }
        ]
    }
    mini_out_path = os.path.join(out_dir, "mini_eval_out.json")
    with open(mini_out_path, "w") as f:
        json.dump(mini_evaluation_results, f, indent=2)
        
    preview_evaluation_results = {
        "metrics_agg": metrics_agg,
        "datasets": [
            {
                "dataset": "synthetic_time_series_v1",
                "examples": examples_out[:1]
            }
        ]
    }
    preview_out_path = os.path.join(out_dir, "preview_eval_out.json")
    with open(preview_out_path, "w") as f:
        json.dump(preview_evaluation_results, f, indent=2)
        
    eval_out_path = os.path.join(out_dir, "eval_out.json")
    with open(eval_out_path, "w") as f:
        json.dump(evaluation_results, f, indent=2)
        
    print("Evaluation completed successfully with correct schema.")

if __name__ == "__main__":
    main()
