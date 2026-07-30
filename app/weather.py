import requests


WEATHER_CODES = {
    0: "☀ Clear Sky",
    1: "🌤 Mainly Clear",
    2: "⛅ Partly Cloudy",
    3: "☁ Overcast",
    45: "🌫 Fog",
    48: "🌫 Depositing Fog",
    51: "🌦 Light Drizzle",
    53: "🌦 Moderate Drizzle",
    55: "🌧 Heavy Drizzle",
    61: "🌦 Light Rain",
    63: "🌧 Moderate Rain",
    65: "🌧 Heavy Rain",
    71: "❄ Light Snow",
    73: "❄ Moderate Snow",
    75: "❄ Heavy Snow",
    80: "🌦 Rain Showers",
    81: "🌧 Heavy Showers",
    82: "🌧 Violent Showers",
    95: "⛈ Thunderstorm",
    96: "⛈ Thunderstorm with Hail",
    99: "⛈ Severe Thunderstorm",
}


def get_weather_description(code):
    return WEATHER_CODES.get(code, "Unknown Weather")


def get_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "wind_speed_10m,"
            "wind_gusts_10m,"
            "precipitation,"
            "rain,"
            "showers,"
            "weather_code,"
            "cloud_cover,"
            "visibility,"
            "is_day"
        ),
        "hourly": (
            "temperature_2m,"
            "precipitation_probability,"
            "rain,"
            "wind_speed_10m"
        ),
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_sum,"
            "precipitation_probability_max,"
            "uv_index_max,"
            "sunrise,"
            "sunset,"
            "wind_speed_10m_max"
        ),
        "forecast_days": 7,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return None

    data = response.json()

    return {
        "current": {
            "temperature": data["current"]["temperature_2m"],
            "humidity": data["current"]["relative_humidity_2m"],
            "wind_speed": data["current"]["wind_speed_10m"],
            "wind_gusts": data["current"]["wind_gusts_10m"],
            "cloud_cover": data["current"]["cloud_cover"],
            "visibility": data["current"]["visibility"],
            "weather_code": data["current"]["weather_code"],
            "condition": get_weather_description(
                data["current"]["weather_code"]
            ),
            "is_day": bool(data["current"]["is_day"]),
        },
        "daily": {
            "dates": data["daily"]["time"],
            "highs": data["daily"]["temperature_2m_max"],
            "lows": data["daily"]["temperature_2m_min"],
            "rain_probability": data["daily"]["precipitation_probability_max"],
            "uv_index": data["daily"]["uv_index_max"],
            "sunrise": data["daily"]["sunrise"],
            "sunset": data["daily"]["sunset"],
            "wind_speed": data["daily"]["wind_speed_10m_max"],
        },
    }