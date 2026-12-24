
def check_facts(original_problem, response):

    """
    Detects predefined suspicious phrases in the AI response.
    This is keyword-based detection, not semantic fact verification.
    """

    # Phrases that may contain unsupported claims
    suspicious_phrases = [
        "manager is unaware",
        "manager does not know",
        "manager ignores",
        "manager is ignoring",
        "manager refuses",
        "manager does not support",
        "manager is not supporting",
        "manager thinks",
        "manager believes",
        "performance evaluation",
        "performance review",
        "performance metrics",
        "decreased performance",
        "poor performance",
        "promotion opportunities",
        "future career opportunities",
        "career advancement",
        "job security",
        "loss of future opportunities",
        "external vendors",
        "manager consistently assigns"
    ]

    # Convert both inputs to lowercase
    original_lower = original_problem.lower()
    response_lower = response.lower()

    flagged_claims = []

    for phrase in suspicious_phrases:

        # Check whether the phrase appears in the AI response
        if phrase in response_lower:

            # Check whether the same information appears
            # in the original user problem
            if phrase not in original_lower:
                flagged_claims.append(phrase)

    return flagged_claims
