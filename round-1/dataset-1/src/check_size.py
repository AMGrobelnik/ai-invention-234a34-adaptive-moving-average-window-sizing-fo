import os

path = "results/full_data_out.json"
size_bytes = os.path.getsize(path)
size_mb = size_bytes / (1024 * 1024)
print(f"full_data_out.json size: {size_mb:.2f} MB")
if size_mb > 100:
    print("Warning: File exceeds 100MB limit!")
else:
    print("File size is within limits.")
