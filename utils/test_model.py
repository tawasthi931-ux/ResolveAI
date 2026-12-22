import pandas as pd
import pickle

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


# 1. Load independent test dataset
data = pd.read_csv("data/test_problems.csv")

X_test = data["text"]
y_test = data["category"]


# 2. Load saved model
with open("models/classifier.pkl", "rb") as file:
    model = pickle.load(file)

# 3. Load saved TF-IDF vectorizer
with open("models/vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)


# 4. Convert test sentences into numerical features
X_test_vectorized = vectorizer.transform(X_test)


# 5. Predict categories
y_pred = model.predict(X_test_vectorized)


# 6. Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\n===== INDEPENDENT TEST RESULTS =====")
print(f"Test Accuracy: {accuracy * 100:.2f}%")


# 7. Compare actual and predicted categories
print("\n===== PREDICTION COMPARISON =====")

comparison = pd.DataFrame({
    "Actual": y_test,
    "Predicted": y_pred
})

print(comparison.to_string(index=False))


# 8. Confusion matrix
labels = model.classes_

print("\n===== CONFUSION MATRIX =====")
print("Category order:", list(labels))

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

print(cm)


# 9. Classification report
print("\n===== CLASSIFICATION REPORT =====")

print(classification_report(
    y_test,
    y_pred,
    labels=labels,
    zero_division=0
))