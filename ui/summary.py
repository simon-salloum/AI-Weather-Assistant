import streamlit as st
from datetime import datetime


def render_summary(current, daily):
    """
    Render detailed weather information for today.
    """

    st.subheader("🌍 Weather Details")

    left, right = st.columns(2)

    with left:
        with st.container(border=True):

            st.markdown("### ☀️ Sun & Sky")

            st.write(f"**Sunrise:** {daily['sunrise'][0]}")
            st.write(f"**Sunset:** {daily['sunset'][0]}")
            st.write(f"**UV Index:** {daily['uv_index'][0]}")
            st.write(f"**Rain Chance:** {daily['rain_probability'][0]}%")

    with right:
        with st.container(border=True):

            st.markdown("### 🌡 Today's Forecast")

            st.write(f"**High:** {daily['highs'][0]}°C")
            st.write(f"**Low:** {daily['lows'][0]}°C")
            st.write(f"**Wind:** {daily['wind_speed'][0]} km/h")

            if current["is_day"]:
                st.success("It is currently daytime.")
            else:
                st.info("It is currently nighttime.")