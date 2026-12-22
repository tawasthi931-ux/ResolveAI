import pandas as pd

# Load dataset
data = pd.read_csv("data/workplace_problems.csv")

print("===== DATASET QUALITY REPORT =====")

# 1. Check dataset dimensions
print("\nDataset Shape:")
print(data.shape)

# 2. Check duplicate records
print("\nDuplicate Rows:")
print(data.duplicated().sum())

# 3. Check duplicate problem descriptions
print("\nDuplicate Texts:")
print(data["text"].duplicated().sum())

# 4. Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# 5. Check category distribution
print("\nCategory Distribution:")
print(data["category"].value_counts())

# 6. Check sentence lengths
data["word_count"] = data["text"].str.split().str.len()

print("\nSentence Length Statistics:")
print(data["word_count"].describe())

# 7. Display sample sentences
print("\nSample Examples:")
print(data.groupby("category")["text"].head(2).to_string(index=False))