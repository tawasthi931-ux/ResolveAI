
import ollama


def employee_advocate(problem):

    prompt = f"""
    You are an Employee Advocate AI Agent.

    Your responsibility is to understand workplace problems
    from the employee's perspective.

    Analyze the following problem:

    {problem}

    Provide your response using these sections:

    1. Employee Perspective
    2. Key Concerns
    3. Possible Risks
    4. Professional Recommendations

    Give practical, empathetic and professional advice.
    Do not make assumptions about facts that are not provided.
    Start directly with your analysis.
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
