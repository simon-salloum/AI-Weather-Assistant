def get_recommendations(current, daily):

    recommendations = {
        "clothing": [],
        "health": [],
        "travel": [],
        "activities": []
    }

    temperature = current["temperature"]
    wind = current["wind_speed"]
    visibility = current["visibility"]

    rain_probability = daily["rain_probability"][0]
    uv = daily["uv_index"][0]

    # -------------------------
    # Clothing
    # -------------------------

    if temperature >= 30:
        recommendations["clothing"].append("👕 Wear very light clothing.")
        recommendations["health"].append("💧 Stay hydrated.")

    elif temperature >= 24:
        recommendations["clothing"].append("👕 Light clothing is recommended.")

    elif temperature >= 18:

        if wind >= 20:
            recommendations["clothing"].append(
                "🧥 A light jacket may be comfortable because it's windy."
            )
        else:
            recommendations["clothing"].append(
                "👕 Comfortable clothing is suitable."
            )

    elif temperature >= 10:
        recommendations["clothing"].append("🧥 Wear a jacket.")

    else:
        recommendations["clothing"].append("🧣 Wear warm winter clothing.")

    # -------------------------
    # Rain
    # -------------------------

    if rain_probability >= 70:
        recommendations["travel"].append("☂ Bring an umbrella.")

    elif rain_probability >= 40:
        recommendations["travel"].append(
            "🌦 There is a chance of rain today."
        )

    # -------------------------
    # UV
    # -------------------------

    if uv >= 8:
        recommendations["health"].append(
            "🧴 Use sunscreen and avoid prolonged sun exposure."
        )

    elif uv >= 6:
        recommendations["health"].append(
            "🧴 Wear sunscreen."
        )

    elif uv >= 3:
        recommendations["health"].append(
            "🕶 Sunglasses are recommended."
        )

    # -------------------------
    # Wind
    # -------------------------

    if wind >= 50:
        recommendations["travel"].append(
            "💨 Avoid outdoor activities due to strong winds."
        )

    elif wind >= 35:
        recommendations["travel"].append(
            "💨 Strong winds expected today."
        )

    elif wind >= 20:
        recommendations["travel"].append(
            "🌬 It may feel windy outdoors."
        )

    # -------------------------
    # Visibility
    # -------------------------

    if visibility < 1000:
        recommendations["travel"].append(
            "🌫 Visibility is poor. Drive carefully."
        )

    # -------------------------
    # Activities
    # -------------------------

    if (
        18 <= temperature <= 27
        and rain_probability < 30
        and wind < 25
    ):
        recommendations["activities"].append(
            "🏃 Great weather for running."
        )

        recommendations["activities"].append(
            "🥾 Great day for hiking."
        )

    if temperature >= 24 and rain_probability < 20:
        recommendations["activities"].append(
            "🏖 Nice weather for the beach."
        )

    if rain_probability >= 70:
        recommendations["activities"].append(
            "🎬 A good day for indoor activities."
        )

    return recommendations