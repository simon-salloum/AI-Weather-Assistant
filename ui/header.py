import streamlit as st
from datetime import datetime


def render_header(city, current):
    """
    Displays the dashboard header.
    """

    left, right = st.columns([4, 1])

    with left:

        st.title("🌤 AI Weather Assistant")

        st.markdown(f"## 📍 {city}")

        st.caption(
            f"{current['condition']} • {'☀️ Day' if current['is_day'] else '🌙 Night'}"
        )

    with right:

        st.metric(
            "Temperature",
            f"{current['temperature']:.1f}°C"
        )

        st.caption(
            datetime.now().strftime("%A")
        )

        st.caption(
            datetime.now().strftime("%d %B %Y")
        )

    st.divider()