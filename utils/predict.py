import pickle
from clarification import ask_clarification, ask_followup


# 1. Load trained ML model
with open("models/classifier.pkl", "rb") as file:
    model = pickle.load(file)

# 2. Load TF-IDF vectorizer
with open("models/vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)


# 3. Prediction function
def predict_problem(problem):

    problem_vectorized = vectorizer.transform([problem])

    probabilities = model.predict_proba(problem_vectorized)[0]

    results = list(zip(model.classes_, probabilities))

    results.sort(key=lambda item: item[1], reverse=True)

    prediction = results[0][0]
    confidence = results[0][1] * 100

    return prediction, confidence, results


# 4. Take original user input
problem = input("Enter your workplace problem: ")


# 5. Initial prediction
prediction, confidence, results = predict_problem(problem)

print("\n===== CATEGORY PROBABILITIES =====")

for category, probability in results:
    print(f"{category}: {probability * 100:.2f}%")

print("\n===== INITIAL PREDICTION =====")
print("Predicted category:", prediction)
print(f"Prediction probability: {confidence:.2f}%")


# 6. Check whether clarification is required
if confidence < 70:

    print("\nResolveAI needs more information.")

    # First clarification
    answers = ask_clarification()

    # Combine all information
    combined_problem = (
        problem + " " +
        answers["selected_category"].replace("_", " ") + " " +
        answers["problem_details"] + " " +
        answers["impact"]
    )

    # 7. Updated prediction
    new_prediction, new_confidence, new_results = predict_problem(
        combined_problem
    )

    print("\n===== UPDATED CATEGORY PROBABILITIES =====")

    for category, probability in new_results:
        print(f"{category}: {probability * 100:.2f}%")

    print("\n===== UPDATED PREDICTION =====")
    print("Predicted category:", new_prediction)
    print(f"Prediction probability: {new_confidence:.2f}%")

    if new_prediction == answers["selected_category"]:
        print("\nUser selection and ML prediction match.")
    else:
        print("\nUser selection and ML prediction do not match.")

    # 8. Ask one follow-up if still below threshold
    if new_confidence < 70:

        print("\nResolveAI is still uncertain.")

        followup_answer = ask_followup(
            answers["selected_category"]
        )

        final_problem = combined_problem + " " + followup_answer

        # Final prediction
        final_prediction, final_confidence, final_results = predict_problem(
            final_problem
        )

        print("\n===== FINAL CATEGORY PROBABILITIES =====")

        for category, probability in final_results:
            print(f"{category}: {probability * 100:.2f}%")

        print("\n===== FINAL PREDICTION =====")
        print("Predicted category:", final_prediction)
        print(f"Prediction probability: {final_confidence:.2f}%")

    else:
        print("\nUpdated prediction is above the chosen threshold.")

else:

    print("\nInitial prediction is above the chosen threshold.")
