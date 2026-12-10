
def calculate_score(light, air):
    score = 100

    # Lighting evaluation
    if light < 25:
        score -= 30
    elif light < 40:
        score -= 15
    elif light > 90:
        score -= 15

    # Relative MQ-135 evaluation
    # Thresholds must be calibrated for your sensor.
    if air > 40000:
        score -= 35
    elif air > 30000:
        score -= 20
    elif air > 20000:
        score -= 10

    return max(0, min(100, score))


def get_status(score):
    if score >= 85:
        return "EXCELLENT"
    elif score >= 70:
        return "GOOD"
    elif score >= 50:
        return "MODERATE"
    else:
        return "POOR"
