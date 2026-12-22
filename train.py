
# # import pandas as pd

# # from sklearn.model_selection import train_test_split
# # from sklearn.feature_extraction.text import TfidfVectorizer
# # from sklearn.linear_model import LogisticRegression
# # from sklearn.metrics import accuracy_score, classification_report

# # # 1. Load dataset
# # data = pd.read_csv("data/workplace_problems.csv")

# # X = data["text"]
# # y = data["category"]

# # # 2. Split dataset
# # X_train, X_test, y_train, y_test = train_test_split(
# #     X,
# #     y,
# #     test_size=0.2,
# #     random_state=42,
# #     stratify=y
# # )

# # # 3. Convert text into numerical features
# # # vectorizer = TfidfVectorizer()
# # vectorizer = TfidfVectorizer(
# #     ngram_range=(1, 2),
# #     max_features=5000,
# #     sublinear_tf=True
# # )

# # X_train_vectorized = vectorizer.fit_transform(X_train)
# # X_test_vectorized = vectorizer.transform(X_test)

# # # 4. Create and train model
# # model = LogisticRegression(max_iter=1000)

# # model.fit(X_train_vectorized, y_train)

# # # 5. Predict test data
# # y_pred = model.predict(X_test_vectorized)

# # print("\nPrediction comparison:")

# # results = pd.DataFrame({
# #     "Input Text": X_test.values,
# #     "Actual": y_test.values,
# #     "Predicted": y_pred
# # })

# # print(results.to_string(index=False))

# # print(results.to_string(index=False))

# # # 6. Evaluate model
# # accuracy = accuracy_score(y_test, y_pred)

# # print("Model Accuracy:", accuracy)

# # print("\nClassification Report:")
# # print(classification_report(y_test, y_pred, zero_division=0))

# # # 7. Save trained model
# # import pickle

# # with open("models/classifier.pkl", "wb") as file:
# #     pickle.dump(model, file)

# # with open("models/vectorizer.pkl", "wb") as file:
# #     pickle.dump(vectorizer, file)

# # print("\nModel evaluation completed!")



# import pandas as pd
# import pickle

# from sklearn.model_selection import StratifiedKFold, cross_val_score
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.linear_model import LogisticRegression
# from sklearn.pipeline import Pipeline

# # 1. Load dataset
# data = pd.read_csv("data/workplace_problems.csv")

# X = data["text"]
# y = data["category"]

# print("Dataset shape:", data.shape)
# print("\nCategory distribution:")
# print(y.value_counts())

# # 2. Create complete ML pipeline
# pipeline = Pipeline([
#     ("tfidf", TfidfVectorizer(
#         ngram_range=(1, 2),
#         max_features=5000,
#         sublinear_tf=True
#     )),
#     ("classifier", LogisticRegression(max_iter=1000))
# ])

# # 3. Create stratified 5-fold cross-validation
# cv = StratifiedKFold(
#     n_splits=5,
#     shuffle=True,
#     random_state=42
# )

# # 4. Evaluate model
# scores = cross_val_score(
#     pipeline,
#     X,
#     y,
#     cv=cv,
#     scoring="accuracy"
# )

# print("\n===== CROSS-VALIDATION RESULTS =====")

# for fold, score in enumerate(scores, start=1):
#     print(f"Fold {fold} Accuracy: {score * 100:.2f}%")

# print(f"\nAverage Accuracy: {scores.mean() * 100:.2f}%")
# print(f"Standard Deviation: {scores.std() * 100:.2f}%")

# # 5. Train final model on complete dataset
# pipeline.fit(X, y)

# # 6. Save trained model and vectorizer separately
# model = pipeline.named_steps["classifier"]
# vectorizer = pipeline.named_steps["tfidf"]

# with open("models/classifier.pkl", "wb") as file:
#     pickle.dump(model, file)

# with open("models/vectorizer.pkl", "wb") as file:
#     pickle.dump(vectorizer, file)

# print("\nFinal model and vectorizer saved successfully!")
# print("Cross-validation completed!")



import pandas as pd
import pickle

from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


# 1. Load dataset
data = pd.read_csv("data/workplace_problems.csv")

X = data["text"]
y = data["category"]

print("Dataset shape:", data.shape)

print("\nCategory distribution:")
print(y.value_counts())


# 2. Create ML pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=5000,
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(max_iter=1000))
])


# 3. Five-fold cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scores = cross_val_score(
    pipeline,
    X,
    y,
    cv=cv,
    scoring="accuracy"
)

print("\n===== CROSS-VALIDATION RESULTS =====")

for fold, score in enumerate(scores, start=1):
    print(f"Fold {fold} Accuracy: {score * 100:.2f}%")

print(f"\nAverage Accuracy: {scores.mean() * 100:.2f}%")
print(f"Standard Deviation: {scores.std() * 100:.2f}%")


# 4. Train final model on complete dataset
pipeline.fit(X, y)


# 5. Predict on training dataset for diagnostic inspection
y_pred = pipeline.predict(X)

print("\n===== TRAINING DATA DIAGNOSTICS =====")

print(f"Training Accuracy: {accuracy_score(y, y_pred) * 100:.2f}%")

print("\n===== CONFUSION MATRIX =====")

labels = pipeline.classes_

cm = confusion_matrix(y, y_pred, labels=labels)

print("Category order:", list(labels))
print(cm)


# 6. Classification report
print("\n===== CLASSIFICATION REPORT =====")

print(classification_report(
    y,
    y_pred,
    labels=labels,
    zero_division=0
))


# 7. Save model and vectorizer
model = pipeline.named_steps["classifier"]
vectorizer = pipeline.named_steps["tfidf"]

with open("models/classifier.pkl", "wb") as file:
    pickle.dump(model, file)

with open("models/vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)


print("\nFinal model and vectorizer saved successfully!")
