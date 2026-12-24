
import ollama


def employee_advocate(problem):

    prompt = f"""
    You are an Employee Advocate AI Agent.

    Analyze the employee's workplace problem
    from the employee's perspective.

    USER PROBLEM:
    {problem}

    STRICT RULES:

    1. Use only facts explicitly mentioned in the problem.
    2. Never invent actions the employee has taken.
    3. Never invent conversations or conflicts.
    4. Do not assume the employee has tried delegation.
    5. Do not diagnose burnout, anxiety or depression.
    6. Describe possible risks as possibilities, not facts.
    7. Do not exaggerate the situation.
    8. Give practical and empathetic recommendations.

    Use these sections:

    1. Employee Perspective
    2. Key Concerns
    3. Possible Risks
    4. Professional Recommendations

    Keep the response concise and relevant.
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
