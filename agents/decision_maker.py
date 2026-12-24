
import json
import ollama


def decision_maker(problem, employee_response, career_response):

    prompt = f"""
You are the Decision Maker Agent of ResolveAI.

Create a practical and professional solution.

USER INFORMATION (PRIMARY SOURCE OF FACTS):
{problem}

EMPLOYEE ADVOCATE SUGGESTIONS:
{employee_response}

CAREER ADVISOR SUGGESTIONS:
{career_response}

RULES:

1. Treat user information as the only source of confirmed facts.
2. Other agents provide suggestions, not verified facts.
3. Never invent manager thoughts, intentions or actions.
4. Do not present possible risks as existing facts.
5. Consider solutions the user has already tried.
6. Do not recommend repeating an unsuccessful solution.
7. Do not assume delegation is possible.
8. Do not invent attachments, conversations or events.
9. Give realistic and specific recommendations.
10. Do not guarantee outcomes.
11. Clearly distinguish user-reported facts from suggestions.
12. Do not add unsupported details to the problem summary.
13. Never recommend prioritization again if the user has already tried it unsuccessfully.
14. Recommend delegation only as an optional solution if delegation is possible.
15. Do not use words such as "always", "consistently" or "frequently" unless the user confirms them.
16. The manager_message must be a ready-to-send message written in the employee's first person.
17. The manager_message must politely explain the workload and request a discussion about priorities or deadlines.
18. Do not write advice about what the manager should understand inside manager_message.
19. Keep the expected_outcome grammatically correct, realistic and concise.
20. Do not introduce new facts about the employee, manager or workplace.
21. Do not repeat the same recommendation using different words.
22. Do not recommend time management or prioritization as the main solution when the user has already tried prioritizing.
23. The main recommendation should focus on discussing workload capacity, task priorities and realistic deadlines with the manager.
24. Do not state that burnout, depression, anxiety or other health conditions exist unless explicitly confirmed by the user.
25. Describe expected outcomes as possibilities, not guaranteed results.
26. If the employee has already tried prioritizing tasks, do not recommend prioritization as a separate action step. Instead, recommend discussing task priorities with the manager.

27. Avoid dramatic or alarming expressions such as "potential breakdowns" when describing ordinary workplace workload problems.

28. Write expected outcomes using words such as "may" or "could" to make clear that improvements are possible, not guaranteed.

Return ONLY valid JSON with exactly these six keys:

{{
  "problem_summary": "A summary in 2-3 sentences.",
  "key_findings": [
    "Finding 1",
    "Finding 2",
    "Finding 3"
  ],
  "recommended_decision": "One main recommendation with explanation.",
  "action_steps": [
    "Step 1",
    "Step 2",
    "Step 3",
    "Step 4"
  ],
  "manager_message": "A polite professional message of 3-5 sentences.",
  "expected_outcome": "Possible improvements without guarantees."
}}

IMPORTANT:
- Exactly 3 key findings.
- Exactly 4 action steps.
- Each action step must be different.
- Do not repeat recommendations.
- Do not include Markdown outside the JSON.
"""

    response = ollama.chat(
        model="qwen2.5:1.5b",
        format="json",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # Parse the AI response
    try:
        result = json.loads(response["message"]["content"])

    except (json.JSONDecodeError, TypeError) as error:
        raise ValueError(
            "Decision Maker returned invalid JSON."
        ) from error

    # Check required JSON keys
    required_keys = {
        "problem_summary",
        "key_findings",
        "recommended_decision",
        "action_steps",
        "manager_message",
        "expected_outcome"
    }

    if not isinstance(result, dict) or set(result.keys()) != required_keys:
        raise ValueError(
            "Decision Maker returned an incorrect JSON structure."
        )

    # Validate list fields
    if not isinstance(result["key_findings"], list):
        raise ValueError("Key findings must be a list.")

    if len(result["key_findings"]) != 3:
        raise ValueError("Decision Maker must return exactly 3 findings.")

    if not isinstance(result["action_steps"], list):
        raise ValueError("Action steps must be a list.")

    if len(result["action_steps"]) < 4:
        raise ValueError(
        "Decision Maker returned fewer than 4 action steps."
    )

    result["action_steps"] = result["action_steps"][:4]

    # Validate text fields
    text_fields = [
        "problem_summary",
        "recommended_decision",
        "manager_message",
        "expected_outcome"
    ]

    for field in text_fields:
        if not isinstance(result[field], str) or not result[field].strip():
            raise ValueError(f"Invalid or empty field: {field}")

    # Validate list contents
    for item in result["key_findings"] + result["action_steps"]:
        if not isinstance(item, str) or not item.strip():
            raise ValueError(
                "Findings and action steps must be non-empty text."
            )

    # Generate final report
    final_answer = f"""
### Problem Summary

{result["problem_summary"]}

### Key Findings

1. {result["key_findings"][0]}
2. {result["key_findings"][1]}
3. {result["key_findings"][2]}

### Recommended Decision

{result["recommended_decision"]}

### Action Plan

1. {result["action_steps"][0]}
2. {result["action_steps"][1]}
3. {result["action_steps"][2]}
4. {result["action_steps"][3]}

### Professional Message to Manager

{result["manager_message"]}

### Expected Outcome

{result["expected_outcome"]}
"""

    return final_answer


