
# import pandas as pd
# from sklearn.feature_extraction.text import TfidfVectorizer

# # Load dataset
# data = pd.read_csv("data/workplace_problems.csv")

# # Create TF-IDF vectorizer
# vectorizer = TfidfVectorizer()

# # Convert text into numerical features
# X = vectorizer.fit_transform(data["text"])

# # Display vocabulary
# print("Vocabulary:")
# print(vectorizer.get_feature_names_out())

# # Display matrix shape
# print("\nTF-IDF Matrix Shape:")
# print(X.shape)

# # Display numerical representation
# print("\nTF-IDF Values:")
# print(X.toarray())









import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

data = pd.read_csv("data/workplace_problems.csv")

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(data["text"])

# Convert TF-IDF matrix into a DataFrame
tfidf_df = pd.DataFrame(
    X.toarray(),
    columns=vectorizer.get_feature_names_out()
)

# Display first sentence
print("Original sentence:")
print(data["text"][0])

print("\nWords with their TF-IDF scores:")

# Display only words having non-zero scores
print(tfidf_df.iloc[0][tfidf_df.iloc[0] > 0])




