
import pickle
from utils.clarification import ask_clarification, ask_followup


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


# 4. Main function for coordinator integration
def analyze_problem(problem):

    # Keep the original problem
    combined_problem = problem

    # Initial prediction
    prediction, confidence, results = predict_problem(combined_problem)

    print("\n===== CATEGORY PROBABILITIES =====")

    for category, probability in results:
        print(f"{category}: {probability * 100:.2f}%")

    print("\n===== INITIAL PREDICTION =====")
    print("Predicted category:", prediction)
    print(f"Prediction probability: {confidence:.2f}%")

    # 5. Check whether clarification is required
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

        # Updated prediction
        prediction, confidence, results = predict_problem(combined_problem)

        print("\n===== UPDATED CATEGORY PROBABILITIES =====")

        for category, probability in results:
            print(f"{category}: {probability * 100:.2f}%")

        print("\n===== UPDATED PREDICTION =====")
        print("Predicted category:", prediction)
        print(f"Updated probability: {confidence:.2f}%")

        if prediction == answers["selected_category"]:
            print("\nUser selection and ML prediction match.")
        else:
            print("\nUser selection and ML prediction do not match.")

        # 6. Ask one follow-up if still below threshold
        if confidence < 70:

            print("\nResolveAI is still uncertain.")

            followup_answer = ask_followup(
                answers["selected_category"]
            )

            combined_problem += " " + followup_answer

            # Final prediction
            prediction, confidence, results = predict_problem(combined_problem)

            print("\n===== FINAL CATEGORY PROBABILITIES =====")

            for category, probability in results:
                print(f"{category}: {probability * 100:.2f}%")

            print("\n===== FINAL PREDICTION =====")
            print("Predicted category:", prediction)
            print(f"Final probability: {confidence:.2f}%")

    return combined_problem, prediction, confidence
