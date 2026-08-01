import numpy as np
import json

with open("results/synthetic_time_series.json") as f:
    data = json.load(f)

ma_errors = []
naive_errors = []

for item in data:
    s = np.array(item["series"])
    # Evaluate forecasting on second half
    half = len(s) // 2
    train, test = s[:half], s[half:]
    
    # Naive forecast: last value of train
    naive_pred = train[-1]
    naive_mse = np.mean((test - naive_pred) ** 2)
    naive_errors.append(naive_mse)
    
    # 3-point moving average forecast of last 3 points
    ma_pred = np.mean(train[-3:])
    ma_mse = np.mean((test - ma_pred) ** 2)
    ma_errors.append(ma_mse)

print(f"Mean Naive MSE: {np.mean(naive_errors):.4f}")
print(f"Mean 3-pt MA MSE: {np.mean(ma_errors):.4f}")
print("Dataset generation & evaluation complete.")
