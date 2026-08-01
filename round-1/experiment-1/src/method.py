import numpy as np
import json
import os

def generate_synthetic_data(n=200, seed=42):
    np.random.seed(seed)
    t = np.arange(n)
    trend = 0.05 * t
    seasonal = 5 * np.sin(2 * np.pi * t / 25)
    noise = np.random.normal(0, 1.0, n)
    series = trend + seasonal + noise
    return series

def main():
    series = generate_synthetic_data()
    window = 3
    
    examples = []
    for i in range(window - 1, len(series) - 1):
        actual_val = series[i + 1]
        past_vals = series[i - window + 1 : i + 1]
        
        ma_pred = float(np.mean(past_vals))
        naive_pred = float(series[i])
        
        example = {
            "input": f"History: {list(np.round(past_vals, 3))}",
            "output": f"Actual: {round(float(actual_val), 3)}",
            "metadata_time_index": int(i + 1),
            "predict_moving_average": f"Pred: {round(ma_pred, 3)}",
            "predict_naive": f"Pred: {round(naive_pred, 3)}"
        }
        examples.append(example)
        
    dataset_obj = {
        "dataset": "synthetic_time_series_v1",
        "examples": examples
    }
    
    output_data = {
        "datasets": [dataset_obj]
    }
    
    os.makedirs("/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_experiment_1", exist_ok=True)
    out_path = "/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/method_out.json"
    with open(out_path, "w") as f:
        json.dump(output_data, f, indent=2)
    
    print("Method executed successfully. Generated", len(examples), "examples.")

if __name__ == "__main__":
    main()
