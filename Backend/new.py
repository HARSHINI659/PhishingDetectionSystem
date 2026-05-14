import pandas as pd
import pickle

# -----------------------------
# Input CSV path
# -----------------------------
INPUT_CSV = "combined_dataset_new.csv"  # Replace with your full CSV path

# -----------------------------
# Create dataset pickle
# -----------------------------
dataset_lookup = {}

# If CSV is very large, read in chunks
CHUNK_SIZE = 100000
reader = pd.read_csv(INPUT_CSV, chunksize=CHUNK_SIZE)

for i, chunk in enumerate(reader):
    print(f"Processing chunk {i+1}...")
    for _, row in chunk.iterrows():
        try:
            url_raw = str(row["url"]).strip()
            label = int(row["label"])
            dataset_lookup[url_raw] = label
        except Exception as e:
            print(f"Skipping row due to error: {e}")

# Save the pickle
with open("datasetfiles_lookup.pkl", "wb") as f:
    pickle.dump(dataset_lookup, f)

print(f"\n✅ Pickle created!")
print(f"Total URLs: {len(dataset_lookup)}")
