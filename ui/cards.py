import streamlit as st


def render_weather_cards(current, weather_score):
    """
    Render dashboard KPI cards.
    """

    st.subheader("📊 Today's Highlights")

    row1 = st.columns(3)

    with row1[0]:
        st.metric(
            "🌡 Temperature",
            f"{current['temperature']:.1f}°C"
        )

    with row1[1]:
        st.metric(
            "⭐ Weather Score",
            f"{weather_score['score']:.1f}/10"
        )

        st.caption(weather_score["stars"])

    with row1[2]:
        st.metric(
            "🌤 Condition",
            current["condition"]
        )

    row2 = st.columns(3)

    with row2[0]:
        st.metric(
            "💧 Humidity",
            f"{current['humidity']}%"
        )

    with row2[1]:
        st.metric(
            "💨 Wind",
            f"{current['wind_speed']} km/h"
        )

    with row2[2]:
        visibility = current["visibility"] / 1000

        st.metric(
            "👀 Visibility",
            f"{visibility:.1f} km"
        )

    row3 = st.columns(3)

    with row3[0]:
        st.metric(
            "☁ Cloud Cover",
            f"{current['cloud_cover']}%"
        )

    with row3[1]:
        st.metric(
            "🌬 Wind Gusts",
            f"{current['wind_gusts']} km/h"
        )

    with row3[2]:

        if current["is_day"]:
            st.success("☀️ Daytime")
        else:
            st.info("🌙 Nighttime")

    st.info(weather_score["summary"])