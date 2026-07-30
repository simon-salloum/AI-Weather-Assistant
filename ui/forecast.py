import streamlit as st
from datetime import datetime


def get_weather_icon(rain_probability, high_temp):
    """
    Return a simple weather icon based on forecast.
    """

    if rain_probability >= 70:
        return "🌧️"

    if rain_probability >= 40:
        return "🌦️"

    if high_temp >= 28:
        return "☀️"

    if high_temp >= 20:
        return "🌤️"

    if high_temp >= 10:
        return "⛅"

    return "☁️"


def render_forecast(daily):
    """
    Render 7-day forecast cards.
    """

    st.subheader("📅 7-Day Forecast")

    columns = st.columns(7)

    for i in range(min(7, len(daily["dates"]))):

        day = datetime.strptime(
            daily["dates"][i],
            "%Y-%m-%d"
        ).strftime("%a")

        icon = get_weather_icon(
            daily["rain_probability"][i],
            daily["highs"][i],
        )

        with columns[i]:

            with st.container(border=True):

                st.markdown(
                    f"<h3 style='text-align:center'>{day}</h3>",
                    unsafe_allow_html=True,
                )

                st.markdown(
                    f"<div style='font-size:42px;text-align:center'>{icon}</div>",
                    unsafe_allow_html=True,
                )

                st.metric(
                    "High",
                    f"{daily['highs'][i]}°C"
                )

                st.metric(
                    "Low",
                    f"{daily['lows'][i]}°C"
                )

                st.caption(
                    f"🌧️ Rain: {daily['rain_probability'][i]}%"
                )

                st.caption(
                    f"💨 Wind: {daily['wind_speed'][i]} km/h"
                )

                st.caption(
                    f"☀️ UV: {daily['uv_index'][i]}"
                )