import streamlit as st

from app.geocoding import get_coordinates
from app.weather import get_weather
from app.weather_score import calculate_weather_score
from app.recommendations import get_recommendations
from app.ai import ask_ai

from ui.styles import load_css
from ui.sidebar import render_sidebar
from ui.header import render_header
from ui.cards import render_weather_cards
from ui.summary import render_summary
from ui.recommendations import render_recommendations
from ui.charts import render_charts
from ui.forecast import render_forecast
from ui.chat import render_chat
from ui.map import render_map

# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Weather Assistant",
    page_icon="🌤",
    layout="wide",
)

load_css()


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

city = render_sidebar()


# --------------------------------------------------
# Get coordinates
# --------------------------------------------------

coordinates = get_coordinates(city)

if coordinates is None:
    st.error("❌ Could not find that city.")
    st.stop()

latitude, longitude = coordinates


# --------------------------------------------------
# Weather data
# --------------------------------------------------

weather = get_weather(latitude, longitude)

current = weather["current"]
daily = weather["daily"]


# --------------------------------------------------
# Weather score
# --------------------------------------------------

weather_score = calculate_weather_score(
    current,
    daily,
)


# --------------------------------------------------
# Recommendations
# --------------------------------------------------

recommendations = get_recommendations(
    current,
    daily,
)


# --------------------------------------------------
# Dashboard
# --------------------------------------------------

render_header(
    city,
    current,
)

render_weather_cards(
    current,
    weather_score,
)

left, right = st.columns(2)

with left:
    render_summary(
        current,
        daily,
    )

with right:
    render_recommendations(
        recommendations,
    )

st.divider()

render_map(
    city,
    latitude,
    longitude,
    current,
)

st.divider()

render_charts(
    daily,
)

st.divider()

render_forecast(
    daily,
)

st.divider()

render_chat(
    weather,
    weather_score,
    recommendations,
    ask_ai,
)