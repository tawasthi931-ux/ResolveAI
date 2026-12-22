
import pandas as pd

# Load training dataset
data = pd.read_csv("data/workplace_problems.csv")

# Select only the two categories
selected = data[
    data["category"].isin([
        "workload_problem",
        "workplace_conflict"
    ])
]

# Display examples category-wise
for category in ["workload_problem", "workplace_conflict"]:

    print("\n" + "=" * 60)
    print("CATEGORY:", category)
    print("=" * 60)

    examples = selected[selected["category"] == category]

    for number, text in enumerate(examples["text"], start=1):
        print(f"{number}. {text}")

