import streamlit as st
import folium
from streamlit_folium import st_folium


def render_map(city, latitude, longitude, current):
    """
    Render interactive weather map.
    """

    st.subheader("🌍 Weather Map")

    weather_map = folium.Map(
        location=[latitude, longitude],
        zoom_start=11,
        control_scale=True,
        tiles="OpenStreetMap",
    )

    popup = f"""
    <b>{city}</b><br>
    🌡 Temperature: {current['temperature']}°C<br>
    ☁ Condition: {current['condition']}<br>
    💧 Humidity: {current['humidity']}%<br>
    💨 Wind: {current['wind_speed']} km/h
    """

    folium.Marker(
        location=[latitude, longitude],
        popup=popup,
        tooltip=city,
        icon=folium.Icon(
            color="blue",
            icon="cloud",
            prefix="fa",
        ),
    ).add_to(weather_map)

    folium.Circle(
        location=[latitude, longitude],
        radius=4000,
        color="#4F9DFF",
        fill=True,
        fill_opacity=0.15,
        weight=2,
    ).add_to(weather_map)

    st_folium(
        weather_map,
        width=None,
        height=500,
        use_container_width=True,
    )