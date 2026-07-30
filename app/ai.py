from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def build_prompt(weather, weather_score, recommendations, question):
    """
    Builds a structured prompt for the AI assistant.
    """

    current = weather["current"]
    daily = weather["daily"]

    prompt = f"""
You are a friendly weather assistant.

Current Weather
---------------
Condition: {current["condition"]}
Temperature: {current["temperature"]}°C
Humidity: {current["humidity"]}%
Wind Speed: {current["wind_speed"]} km/h
Wind Gusts: {current["wind_gusts"]} km/h
Cloud Cover: {current["cloud_cover"]}%
Visibility: {current["visibility"] / 1000:.1f} km

Today's Forecast
----------------
High: {daily["highs"][0]}°C
Low: {daily["lows"][0]}°C
Rain Probability: {daily["rain_probability"][0]}%
UV Index: {daily["uv_index"][0]}

Weather Score
-------------
Score: {weather_score["score"]}/10
Rating: {weather_score["summary"]}

Recommendations
---------------
"""

    for category, items in recommendations.items():

        prompt += f"\n{category.title()}:\n"

        if items:
            for item in items:
                prompt += f"- {item}\n"
        else:
            prompt += "- None\n"

    prompt += f"""

User Question
-------------
{question}

Instructions
------------
Use the weather information, weather score and recommendations when answering.

Keep your answer:
- Friendly
- Practical
- Accurate
- Under 200 words

Do not invent weather conditions that are not provided.
"""

    return prompt


def ask_ai(weather, weather_score, recommendations, question):

    prompt = build_prompt(
        weather,
        weather_score,
        recommendations,
        question
    )

    response = client.responses.create(
        model="gpt-4.1",
        input=prompt
    )

    return response.output_text