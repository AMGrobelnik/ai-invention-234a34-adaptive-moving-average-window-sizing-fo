import json
import os

def main():
    with open("results/synthetic_time_series.json") as f:
        synth_data = json.load(f)
    
    examples = []
    for item in synth_data:
        series = item["series"]
        half = len(series) // 2
        train = series[:half]
        test = series[half:]
        
        examples.append({
            "input": json.dumps(train),
            "output": json.dumps(test),
            "metadata_fold": 0,
            "metadata_noise_level": item["noise_level"],
            "metadata_frequency": item["frequency"],
            "metadata_row_index": int(item["id"].split("_")[1])
        })
    
    output_structure = {
        "datasets": [
            {
                "dataset": "synthetic_time_series",
                "examples": examples
            }
        ]
    }
    
    os.makedirs("results", exist_ok=True)
    with open("results/full_data_out.json", "w") as f:
        json.dump(output_structure, f, indent=2)
    
    # Mini (3 examples)
    mini_data = {
        "datasets": [
            {
                "dataset": "synthetic_time_series",
                "examples": examples[:3]
            }
        ]
    }
    with open("results/mini_data_out.json", "w") as f:
        json.dump(mini_data, f, indent=2)
        
    # Preview (10 examples)
    preview_data = {
        "datasets": [
            {
                "dataset": "synthetic_time_series",
                "examples": examples[:10]
            }
        ]
    }
    with open("results/preview_data_out.json", "w") as f:
        json.dump(preview_data, f, indent=2)
        
    print("Successfully generated full, mini, and preview datasets.")

if __name__ == "__main__":
    main()

