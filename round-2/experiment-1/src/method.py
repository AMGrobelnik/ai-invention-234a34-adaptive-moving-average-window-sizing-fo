import json
import numpy as np
import os
from scipy.stats import ttest_rel

def adaptive_moving_average_forecast(train_series, test_length, min_window=2, max_window=10):
    history = list(train_series)
    forecasts = []
    
    for step in range(test_length):
        if len(history) >= min_window:
            recent = history[-min_window:]
            vol = float(np.std(recent))
        else:
            vol = 0.0
            
        if vol > 1.0:
            window_size = min_window
        elif vol > 0.5:
            window_size = (min_window + max_window) // 2
        else:
            window_size = max_window
            
        window_size = max(1, min(window_size, len(history)))
        val = float(np.mean(history[-window_size:]))
        forecasts.append(val)
        history.append(val)
        
    return forecasts

def fixed_moving_average_forecast(train_series, test_length, window=3):
    history = list(train_series)
    forecasts = []
    for step in range(test_length):
        w = min(window, len(history))
        val = float(np.mean(history[-w:]))
        forecasts.append(val)
        history.append(val)
    return forecasts

def naive_forecast(train_series, test_length):
    history = list(train_series)
    forecasts = []
    for step in range(test_length):
        val = float(history[-1])
        forecasts.append(val)
        history.append(val)
    return forecasts

def main():
    data_path = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/full_data_out.json"
    if not os.path.exists(data_path):
        data_path = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/mini_data_out.json"
        
    print(f"Loading data from {data_path}...")
    with open(data_path, "r") as f:
        data = json.load(f)
        
    examples = data["datasets"][0]["examples"]
    print(f"Loaded {len(examples)} examples.")
    
    ama_mse_list = []
    fma_mse_list = []
    naive_mse_list = []
    
    formatted_examples = []
    
    for idx, ex in enumerate(examples):
        train = json.loads(ex["input"])
        true_test = json.loads(ex["output"])
        test_len = len(true_test)
        
        ama_preds = adaptive_moving_average_forecast(train, test_len)
        fma_preds = fixed_moving_average_forecast(train, test_len, window=3)
        naive_preds = naive_forecast(train, test_len)
        
        ama_mse = float(np.mean((np.array(ama_preds) - np.array(true_test)) ** 2))
        fma_mse = float(np.mean((np.array(fma_preds) - np.array(true_test)) ** 2))
        naive_mse = float(np.mean((np.array(naive_preds) - np.array(true_test)) ** 2))
        
        ama_mse_list.append(ama_mse)
        fma_mse_list.append(fma_mse)
        naive_mse_list.append(naive_mse)
        
        formatted_ex = {
            "input": ex["input"],
            "output": ex["output"],
            "metadata_fold": int(ex.get("metadata_fold", 0)),
            "metadata_noise_level": str(ex.get("metadata_noise_level", 0.0)),
            "metadata_frequency": str(ex.get("metadata_frequency", 0.0)),
            "predict_ama": json.dumps(ama_preds),
            "predict_fma": json.dumps(fma_preds),
            "predict_naive": json.dumps(naive_preds),
            "metadata_ama_mse": str(ama_mse),
            "metadata_fma_mse": str(fma_mse),
            "metadata_naive_mse": str(naive_mse)
        }
        formatted_examples.append(formatted_ex)
        
    mean_ama_mse = float(np.mean(ama_mse_list))
    mean_fma_mse = float(np.mean(fma_mse_list))
    mean_naive_mse = float(np.mean(naive_mse_list))
    
    t_stat_fma, p_val_fma = ttest_rel(ama_mse_list, fma_mse_list)
    t_stat_naive, p_val_naive = ttest_rel(ama_mse_list, naive_mse_list)
    
    output_structure = {
        "metadata": {
            "mean_ama_mse": mean_ama_mse,
            "mean_fma_mse": mean_fma_mse,
            "mean_naive_mse": mean_naive_mse,
            "t_stat_ama_vs_fma": float(t_stat_fma),
            "p_val_ama_vs_fma": float(p_val_fma),
            "t_stat_ama_vs_naive": float(t_stat_naive),
            "p_val_ama_vs_naive": float(p_val_naive)
        },
        "datasets": [
            {
                "dataset": "synthetic_time_series",
                "examples": formatted_examples
            }
        ]
    }
    
    os.makedirs("results", exist_ok=True)
    
    for path in ["method_out.json", "full_method_out.json", "results/method_out.json", "results/full_method_out.json"]:
        with open(path, "w") as f:
            json.dump(output_structure, f, indent=2)
            
    mini_struct = {
        "metadata": output_structure["metadata"],
        "datasets": [
            {
                "dataset": "synthetic_time_series",
                "examples": formatted_examples[:3]
            }
        ]
    }
    for path in ["mini_method_out.json", "preview_method_out.json", "results/mini_method_out.json", "results/preview_method_out.json"]:
        with open(path, "w") as f:
            json.dump(mini_struct, f, indent=2)
            
    print("Successfully regenerated all files following exp_gen_sol_out schema.")

if __name__ == "__main__":
    main()
