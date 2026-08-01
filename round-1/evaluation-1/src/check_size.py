import os

for fname in ["eval_out.json", "full_eval_out.json"]:
    size = os.path.getsize(fname)
    print(f"{fname}: {size} bytes")
    assert size < 100 * 1024 * 1024, f"{fname} exceeds 100MB limit!"
print("File size check passed.")
