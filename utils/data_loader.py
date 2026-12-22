
import pandas as pd

# Load original dataset
data = pd.read_csv("data/workplace_problems.csv")

# Remove accidental repeated headers
data = data[data["text"].astype(str).str.strip() != "text"]

# Remove rows with missing values
data = data.dropna(subset=["text", "category"])

# Remove empty text or category values
data = data[
    (data["text"].astype(str).str.strip() != "") &
    (data["category"].astype(str).str.strip() != "")
]

# Remove duplicates
data = data.drop_duplicates()

# Save cleaned dataset
data.to_csv("data/workplace_problems.csv", index=False)

# Verify dataset
print("Dataset cleaned successfully!")

print("\nDataset shape:")
print(data.shape)

print("\nMissing values:")
print(data.isnull().sum())

print("\nCategory counts:")
print(data["category"].value_counts())
