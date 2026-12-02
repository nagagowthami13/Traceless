
# TraceLess Digital Exposure Score Calculator

def calculate_score(answers):
    weights = [25, 25, 20, 20, 10]
    score = 0

    for i in range(len(answers)):
        if answers[i] == "yes":
            score += weights[i]

    return score


def get_risk_level(score):
    if score <= 20:
        return "Low"
    elif score <= 40:
        return "Moderate"
    elif score <= 60:
        return "High"
    else:
        return "Very High"


def get_suggestions(answers):
    suggestions = []

    if answers[0] == "yes":
        suggestions.append("Make your social media profile private.")

    if answers[1] == "yes":
        suggestions.append("Use strong and unique passwords.")

    if answers[2] == "yes":
        suggestions.append("Remove unnecessary app permissions.")

    if answers[3] == "yes":
        suggestions.append("Avoid sharing personal information publicly.")

    if answers[4] == "yes":
        suggestions.append("Turn off unnecessary location sharing.")

    return suggestions


def get_results(answers):
    score = calculate_score(answers)
    risk = get_risk_level(score)
    suggestions = get_suggestions(answers)

    return {
        "score": score,
        "risk": risk,
        "suggestions": suggestions
    }
