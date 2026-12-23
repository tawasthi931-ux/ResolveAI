
import ollama


def career_advisor(problem):

    prompt = f"""
    You are a Professional Career Advisor AI Agent.

    Analyze this workplace problem from a career development
    and professional growth perspective:

    {problem}

    Structure your response using these sections:

    1. Professional Perspective
    2. Career Considerations
    3. Potential Challenges
    4. Career Development Recommendations

    Give practical, realistic and professional advice.

    Do not invent facts about the employee.
    Avoid unnecessary repetition.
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
