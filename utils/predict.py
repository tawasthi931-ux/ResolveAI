
import pickle
# from clarification import ask_clarification
from clarification import ask_clarification, ask_followup


# Load trained model
with open("models/classifier.pkl", "rb") as file:
    model = pickle.load(file)

# Load TF-IDF vectorizer
with open("models/vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)


# Prediction function

# def predict_problem(problem):

#     problem_vectorized = vectorizer.transform([problem])

#     prediction = model.predict(problem_vectorized)[0]

#     probabilities = model.predict_proba(problem_vectorized)[0]

#     confidence = max(probabilities) * 100

#     return prediction, confidence

def predict_problem(problem):

    problem_vectorized = vectorizer.transform([problem])

    probabilities = model.predict_proba(problem_vectorized)[0]

    # Pair every category with its probability
    results = list(zip(model.classes_, probabilities))

    # Sort from highest to lowest probability
    results.sort(key=lambda item: item[1], reverse=True)

    prediction = results[0][0]
    confidence = results[0][1] * 100

    return prediction, confidence, results



# Take original user input
problem = input("Enter your workplace problem: ")

# First prediction
prediction, confidence, results = predict_problem(problem)

print("\n===== CATEGORY PROBABILITIES =====")

for category, probability in results:
    print(f"{category}: {probability * 100:.2f}%")

print("\n===== INITIAL PREDICTION =====")
print("Predicted category:", prediction)
print(f"Prediction probability: {confidence:.2f}%")


# Check uncertainty
if confidence < 70:

    print("\nResolveAI needs more information.")

    # Ask clarification questions
    answers = ask_clarification()

    # Combine original problem and clarification answers
    # combined_problem = (
    #     problem + " " +
    #     answers["problem_details"] + " " +
    #     answers["impact"]
    # )

    combined_problem = (
    problem + " " +
    answers["selected_category"].replace("_", " ") + " " +
    answers["problem_details"] + " " +
    answers["impact"]
    )

    # Predict again
    new_prediction, new_confidence, new_results = predict_problem(combined_problem)
    if new_prediction == answers["selected_category"]:
        print("\nUser selection and ML prediction match.")
    else:
        print("\nUser selection and ML prediction do not match.")
        print("ResolveAI needs further clarification.")

    print("\n===== UPDATED CATEGORY PROBABILITIES =====")
    for category, probability in new_results:
        print(f"{category}: {probability * 100:.2f}%")

    print("\n===== UPDATED PREDICTION =====")
    print("Predicted category:", new_prediction)
    print(f"Prediction probability: {new_confidence:.2f}%")

#     if new_confidence >= 70:
#         print("\nResolveAI has a relatively high-probability prediction.")
#     else:
#         print("\nResolveAI is still uncertain.")
#         print("More information or human review may be needed.")

# else:

#     print("\nResolveAI has a relatively high-probability prediction.")

if confidence < 70:

    # First clarification
    answers = ask_clarification()

    combined_problem = (
    problem + " " +
    answers["selected_category"].replace("_", " ") + " " +
    answers["problem_details"] + " " +
    answers["impact"]
    )


    # Updated prediction
    new_prediction, new_confidence, new_results = predict_problem(combined_problem)

    # Second clarification (your block)
    if new_confidence < 70:
        followup_answer = ask_followup(answers["selected_category"])

        final_problem = combined_problem + " " + followup_answer

        final_prediction, final_confidence, final_results = predict_problem(final_problem)

        print("\n===== FINAL PREDICTION =====")
        print("Predicted category:", final_prediction)
        print(f"Prediction probability: {final_confidence:.2f}%")

    else:
        print("\nResolveAI has a prediction above its current threshold.")

else:
    print("\nResolveAI has a prediction above its current threshold.")