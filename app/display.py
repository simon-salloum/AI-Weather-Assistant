def display_current_weather(city, current):

    print(f"\nCurrent Weather in {city}")
    print("-" * 40)

    print(f"🌤 Condition   : {current['condition']}")
    print(f"🌡 Temperature : {current['temperature']}°C")
    print(f"💧 Humidity    : {current['humidity']}%")
    print(f"💨 Wind Speed  : {current['wind_speed']} km/h")
    print(f"🌬 Wind Gusts  : {current['wind_gusts']} km/h")
    print(f"☁ Cloud Cover : {current['cloud_cover']}%")
    print(f"👀 Visibility  : {current['visibility'] / 1000:.1f} km")

    if current["is_day"]:
        print("☀ It is currently daytime.")
    else:
        print("🌙 It is currently nighttime.")


def display_forecast(daily):

    print("\n7-Day Forecast")
    print("-" * 40)

    for i in range(len(daily["dates"])):

        print(f"""
📅 {daily['dates'][i]}
   🌡 High: {daily['highs'][i]}°C
   ❄ Low : {daily['lows'][i]}°C
   🌧 Rain Chance: {daily['rain_probability'][i]}%
   ☀ UV Index: {daily['uv_index'][i]}
   💨 Max Wind: {daily['wind_speed'][i]} km/h
   🌅 Sunrise: {daily['sunrise'][i][-5:]}
   🌇 Sunset : {daily['sunset'][i][-5:]}
""")


def display_weather_score(weather_score):

    print("\nToday's Weather Score")
    print("-" * 40)

    print(weather_score["stars"])
    print(f"{weather_score['score']} / 10")
    print(weather_score["summary"])


def display_recommendations(recommendations):

    print("\nToday's Recommendations")
    print("-" * 40)

    for category, items in recommendations.items():

        if not items:
            continue

        print(f"\n{category.title()}")

        for item in items:
            print(f"  {item}")


def display_ai_response(answer):

    print("\nAI Weather Assistant")
    print("-" * 40)
    print(answer)