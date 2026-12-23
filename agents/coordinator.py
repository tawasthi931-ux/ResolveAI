
from agents.employee_advocate import employee_advocate
from agents.career_advisor import career_advisor


def coordinate_agents(problem):

    print("\n========== RESOLVEAI AI AGENT DISCUSSION ==========")

    print("\nGenerating Employee Advocate analysis...")
    employee_response = employee_advocate(problem)

    print("\nGenerating Career Advisor analysis...")
    career_response = career_advisor(problem)

    print("\n========== EMPLOYEE ADVOCATE ==========")
    print(employee_response)

    print("\n========== CAREER ADVISOR ==========")
    print(career_response)

    return employee_response, career_response


if __name__ == "__main__":

    user_problem = input("\nEnter your workplace problem: ")

    coordinate_agents(user_problem)
