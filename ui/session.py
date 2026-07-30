import streamlit as st


def initialize_session():

    defaults = {
        "weather": None,
        "current": None,
        "daily": None,
        "weather_score": None,
        "recommendations": None,
        "city": "Stockholm",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value