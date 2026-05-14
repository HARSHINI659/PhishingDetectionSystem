import pandas as pd

# Load your dataset (since it's a CSV file)
df = pd.read_csv("combined_dataset_new.csv")

# Show first few rows (optional)
print(df.head())

# Check columns
print("Columns:", df.columns.tolist())

# Count labels (0 = legitimate, 1 = phishing)
label_counts = df['label'].value_counts()

print("\n🔹 URL Label Distribution:")
print(label_counts)

# Separate counts
legit_count = label_counts.get(0, 0)
phish_count = label_counts.get(1, 0)

print(f"\n✅ Legitimate URLs (0): {legit_count}")
print(f"🚨 Phishing URLs (1): {phish_count}")
print(f"\n📊 Total URLs: {len(df)}")
