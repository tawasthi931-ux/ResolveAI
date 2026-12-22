
# # def ask_clarification():

# #     print("\nResolveAI: I need a little more information.")

# #     print("\n1. What is your problem related to?")
# #     print("1. Workplace")
# #     print("2. Salary")
# #     print("3. Internship")
# #     print("4. Career")
# #     print("5. Interview")
# #     print("6. Workload")
# #     print("7. Something else")

# #     choice = input("\nEnter your choice (1-7): ")

# #     print("\n2. Please explain what happened.")
# #     problem_details = input("Your answer: ")

# #     print("\n3. How is this situation affecting you?")
# #     impact = input("Your answer: ")

# #     print("\n===== CLARIFICATION SUMMARY =====")

# #     print("Selected area:", choice)
# #     print("Problem details:", problem_details)
# #     print("Impact:", impact)

# #     return {
# #         "choice": choice,
# #         "problem_details": problem_details,
# #         "impact": impact
# #     }


# # if __name__ == "__main__":
# #     ask_clarification()



# def ask_clarification():

#     print("\nResolveAI: I need a little more information.")

#     print("\n1. What is your problem related to?")
#     print("1. Workplace")
#     print("2. Salary")
#     print("3. Internship")
#     print("4. Career")
#     print("5. Interview")
#     print("6. Workload")
#     print("7. Something else")

#     category_mapping = {
#         "1": "workplace_conflict",
#         "2": "salary_negotiation",
#         "3": "internship_rejection",
#         "4": "career_confusion",
#         "5": "interview_anxiety",
#         "6": "workload_problem",
#         "7": "unknown"
#     }

#     choice = input("\nEnter your choice (1-7): ")

#     selected_category = category_mapping.get(choice, "unknown")

#     print("\n2. Please explain what happened.")
#     problem_details = input("Your answer: ")

#     print("\n3. How is this situation affecting you?")
#     impact = input("Your answer: ")

#     print("\n===== CLARIFICATION SUMMARY =====")
#     print("Selected area:", selected_category)
#     print("Problem details:", problem_details)
#     print("Impact:", impact)

#     return {
#         "choice": choice,
#         "selected_category": selected_category,
#         "problem_details": problem_details,
#         "impact": impact
#     }


# if __name__ == "__main__":
#     ask_clarification()




def ask_clarification():

    print("\nResolveAI: I need a little more information.")

    print("\n1. What is your problem related to?")
    print("1. Workplace")
    print("2. Salary")
    print("3. Internship")
    print("4. Career")
    print("5. Interview")
    print("6. Workload")
    print("7. Something else")

    category_mapping = {
        "1": "workplace_conflict",
        "2": "salary_negotiation",
        "3": "internship_rejection",
        "4": "career_confusion",
        "5": "interview_anxiety",
        "6": "workload_problem",
        "7": "unknown"
    }

    # Validate user's category selection
    while True:

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice in category_mapping:
            selected_category = category_mapping[choice]
            break

        print("Invalid choice! Please enter a number between 1 and 7.")

    # Category-specific questions
    questions = {
        "workplace_conflict": (
            "What happened between you and your colleague or manager?",
            "How is this conflict affecting your work?"
        ),

        "salary_negotiation": (
            "What salary or compensation issue are you facing?",
            "How is this situation affecting your career or finances?"
        ),

        "internship_rejection": (
            "What happened during your internship application?",
            "How has this rejection affected your confidence or plans?"
        ),

        "career_confusion": (
            "Which career options are you confused between?",
            "What is making this career decision difficult?"
        ),

        "interview_anxiety": (
            "Which part of the interview makes you nervous?",
            "How does this nervousness affect your interview performance?"
        ),

        "workload_problem": (
            "What tasks or responsibilities are causing excessive workload?",
            "How is this workload affecting your health, productivity or personal time?"
        ),

        "unknown": (
            "Please describe what happened.",
            "How is this situation affecting you?"
        )
    }

    question1, question2 = questions[selected_category]

    print("\n2. " + question1)
    problem_details = input("Your answer: ")

    print("\n3. " + question2)
    impact = input("Your answer: ")

    # Display clarification summary
    print("\n===== CLARIFICATION SUMMARY =====")
    print("Selected area:", selected_category)
    print("Problem details:", problem_details)
    print("Impact:", impact)

    return {
        "choice": choice,
        "selected_category": selected_category,
        "problem_details": problem_details,
        "impact": impact
    }


def ask_followup(selected_category):

    followup_questions = {
        "workload_problem":
            "What is the main reason you cannot complete your assigned tasks?",

        "workplace_conflict":
            "Have you already discussed this issue with the person involved?",

        "salary_negotiation":
            "Have you discussed your salary expectations with your manager or recruiter?",

        "internship_rejection":
            "Did you receive any feedback explaining why your application was rejected?",

        "career_confusion":
            "Which career options are you currently considering?",

        "interview_anxiety":
            "Which interview situation makes you most nervous?"
    }

    question = followup_questions.get(
        selected_category,
        "Can you explain a little more about your situation?"
    )

    print("\nResolveAI needs one more detail.")
    print(question)

    answer = input("Your answer: ")

    return answer


if __name__ == "__main__":
    ask_clarification()
