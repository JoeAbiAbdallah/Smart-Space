
def generate_recommendations(light, air):

    suggestions = []

    if light < 25:
        suggestions.append("Increase room lighting.")

    elif light > 90:
        suggestions.append("Reduce excessive lighting.")

    if air > 40000:
        suggestions.append(
            "Check ventilation and possible pollution sources."
        )

    elif air > 30000:
        suggestions.append(
            "Monitor air conditions and improve ventilation."
        )

    if not suggestions:
        suggestions.append(
            "Room conditions look good. Keep monitoring."
        )

    return suggestions
