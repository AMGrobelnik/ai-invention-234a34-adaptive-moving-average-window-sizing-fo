import numpy as np
import json
import os

def generate_synthetic_dataset():
    np.random.seed(42)
    n_series = 50
    length = 150
    datasets = []
    
    for i in range(n_series):
        t = np.linspace(0, 10, length)
        freq = np.random.uniform(0.5, 2.0)
        trend = np.random.uniform(-0.1, 0.1) * t
        signal = np.sin(freq * t) + trend
        
        # Add random walk noise or gaussian noise
        noise_level = np.random.choice([0.1, 0.5, 1.0])
        noise = np.random.normal(0, noise_level, length)
        series = signal + noise
        
        # Compute moving average forecast vs naive forecast
        ma = np.convolve(series, np.ones(3)/3, mode='valid')
        # evaluation: MSE of MA vs Naive (last value) on validation set
        
        datasets.append({
            "id": f"synth_{i}",
            "noise_level": float(noise_level),
            "frequency": float(freq),
            "series": series.tolist()
        })
        
    os.makedirs("results", exist_ok=True)
    with open("results/synthetic_time_series.json", "w") as f:
        json.dump(datasets, f, indent=2)
    print("Generated synthetic dataset with", len(datasets), "series.")

if __name__ == "__main__":
    generate_synthetic_dataset()
