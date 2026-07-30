import streamlit as st


def render_sidebar():

    if "city" not in st.session_state:
        st.session_state["city"] = "Stockholm"

    with st.sidebar:

        # ---------- LOGO ----------

        st.markdown(
            """
            <div style="text-align:center;">
                <div style="font-size:64px;">🌤️</div>
                <h2 style="margin-bottom:0;">AI Weather</h2>
                <p style="color:#9CA3AF;">
                    Modern Weather Dashboard
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        # ---------- SEARCH ----------

        st.markdown("### 🔍 Search")

        city = st.text_input(
            "City",
            value=st.session_state["city"],
            label_visibility="collapsed",
            placeholder="Search a city...",
        )

        if st.button("Search Weather", use_container_width=True):

            city = city.strip()

            if city:
                st.session_state["city"] = city
                st.rerun()

        st.write("")
        st.divider()

        # ---------- LOCATION ----------

        st.markdown("### 📍 Current Location")

        with st.container(border=True):

            st.markdown(
                f"""
### {st.session_state["city"]}

Current weather location
"""
            )

        st.write("")
        st.divider()

        # ---------- TECH ----------

        st.markdown("### 🛠 Built With")

        col1, col2 = st.columns(2)

        with col1:
            st.caption("🐍 Python")
            st.caption("📊 Plotly")
            st.caption("🌤 Open-Meteo")

        with col2:
            st.caption("🤖 OpenAI")
            st.caption("🗺️ Folium")
            st.caption("⚡ Streamlit")

        st.write("")
        st.divider()

        # ---------- FOOTER ----------

        st.caption(
            """
Made with ❤️ in Python

Version 2.0
"""
        )

    return st.session_state["city"]