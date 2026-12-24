from utils.fact_checker import check_facts
from utils.predict import analyze_problem
from agents.decision_maker import decision_maker
from agents.employee_advocate import employee_advocate
from agents.career_advisor import career_advisor


def coordinate_agents(problem):
    original_problem = problem

    print("\n========== RESOLVEAI AI AGENT DISCUSSION ==========")

    
    print("\n========== ML PROBLEM CLASSIFICATION ==========")
    combined_problem, prediction, confidence = analyze_problem(problem)

    print("\nProblem category:", prediction)
    print(f"Confidence: {confidence:.2f}%")

    problem = combined_problem
    
    print("\nGenerating Employee Advocate analysis...")
    employee_response = employee_advocate(problem)

    print("\nGenerating Career Advisor analysis...")
    career_response = career_advisor(problem)

    print("\n========== EMPLOYEE ADVOCATE ==========")
    print(employee_response)

    print("\n========== CAREER ADVISOR ==========")
    print(career_response)

    print("\nGenerating Decision Maker analysis...")

    final_decision = decision_maker(
        problem,
        employee_response,
        career_response
    )
    flagged_claims = check_facts(combined_problem, final_decision)

    if flagged_claims:
        print("\n⚠️ Fact Checker Warning!")
        print("Potentially unsupported claims detected:")

        for claim in flagged_claims:
           print("-", claim)

    else:
       print("\nFact Checker: No predefined suspicious phrases detected.")
       print("Note: This check does not guarantee that all AI-generated claims are factual.")

    print("\n========== FINAL DECISION ==========")
    print(final_decision)

    return employee_response, career_response, final_decision


if __name__ == "__main__":

    user_problem = input("\nEnter your workplace problem: ")

    coordinate_agents(user_problem)
