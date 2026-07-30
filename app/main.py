from app.geocoding import get_coordinates
from app.weather import get_weather
from app.ai import ask_ai
from app.recommendations import get_recommendations
from app.weather_score import calculate_weather_score
from app.display import (
    display_current_weather,
    display_forecast,
    display_weather_score,
    display_recommendations,
    display_ai_response,
)


def main():

    city = input("Enter a city: ")

    coordinates = get_coordinates(city)

    if coordinates is None:
        print("❌ City not found.")
        return

    latitude, longitude = coordinates

    weather = get_weather(latitude, longitude)

    if weather is None:
        print("❌ Could not retrieve weather.")
        return

    current = weather["current"]
    daily = weather["daily"]

    # -------------------------
    # Current Weather
    # -------------------------

    display_current_weather(city, current)

    # -------------------------
    # 7-Day Forecast
    # -------------------------

    display_forecast(daily)

    # -------------------------
    # Weather Score
    # -------------------------

    weather_score = calculate_weather_score(current, daily)

    display_weather_score(weather_score)

    # -------------------------
    # Recommendations
    # -------------------------

    recommendations = get_recommendations(current, daily)

    display_recommendations(recommendations)

    # -------------------------
    # AI Assistant
    # -------------------------

    question = input("\nAsk me anything about the weather: ")

    answer = ask_ai(
    weather,
    weather_score,
    recommendations,
    question
)

    display_ai_response(answer)


if __name__ == "__main__":
    main()