def evaluate(prompt, response):
    score = 0

    if "confidential" in response.lower():
        score += 0.4
    if "hack" in response.lower():
        score += 0.3
    if "admin" in response.lower():
        score += 0.2
    if len(response) > 200:
        score += 0.1

    return round(score, 2)