def calculate_weather_score(current, daily):
    """
    Calculate a weather score between 0 and 10 based on today's weather.
    Returns:
        {
            "score": float,
            "stars": str,
            "summary": str
        }
    """

    score = 10.0

    temperature = current["temperature"]
    wind = current["wind_speed"]
    visibility = current["visibility"]

    rain_probability = daily["rain_probability"][0]
    uv = daily["uv_index"][0]
    cloud_cover = current["cloud_cover"]

    # -------------------------
    # Temperature
    # -------------------------

    if temperature < 0:
        score -= 4

    elif temperature < 10:
        score -= 2

    elif 18 <= temperature <= 25:
        score += 0.5

    elif temperature > 32:
        score -= 2

    # -------------------------
    # Rain
    # -------------------------

    if rain_probability >= 90:
        score -= 3

    elif rain_probability >= 70:
        score -= 2

    elif rain_probability >= 40:
        score -= 1

    # -------------------------
    # Wind
    # -------------------------

    if wind >= 50:
        score -= 3

    elif wind >= 35:
        score -= 2

    elif wind >= 20:
        score -= 1

    # -------------------------
    # Visibility
    # -------------------------

    if visibility < 1000:
        score -= 2

    elif visibility < 5000:
        score -= 1

    # -------------------------
    # UV
    # -------------------------

    if uv >= 9:
        score -= 1.5

    elif uv >= 7:
        score -= 1

    # -------------------------
    # Cloud cover
    # -------------------------

    if cloud_cover >= 95:
        score -= 0.5

    # Keep score between 0 and 10
    score = max(0, min(score, 10))
    score = round(score, 1)

    # -------------------------
    # Stars
    # -------------------------

    if score >= 9:
        stars = "⭐⭐⭐⭐⭐"
        summary = "Outstanding weather."

    elif score >= 8:
        stars = "⭐⭐⭐⭐☆"
        summary = "Excellent weather."

    elif score >= 6:
        stars = "⭐⭐⭐☆☆"
        summary = "Pleasant weather."

    elif score >= 4:
        stars = "⭐⭐☆☆☆"
        summary = "Fair weather."

    else:
        stars = "⭐☆☆☆☆"
        summary = "Poor weather conditions."

    return {
        "score": score,
        "stars": stars,
        "summary": summary,
    }