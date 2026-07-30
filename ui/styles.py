import streamlit as st


def load_css():
    st.markdown(
        """
        <style>

        /* ==================================================
           GLOBAL
        ================================================== */

        .stApp {
            background: #0E1117;
        }

        .block-container {
            max-width: 1400px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        h1, h2, h3 {
            color: white;
            font-weight: 700;
        }

        p {
            color: #D1D5DB;
        }

        /* ==================================================
           SIDEBAR
        ================================================== */

        section[data-testid="stSidebar"] {
            background: #181A20;
            border-right: 1px solid #2D3748;
        }

        section[data-testid="stSidebar"] .block-container {
            padding-top: 1.5rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }

        /* ==================================================
           METRIC CARDS
        ================================================== */

        div[data-testid="stMetric"] {
            background: #1B1F27;
            border: 1px solid #2B313C;
            border-radius: 14px;
            padding: 18px;
            box-shadow: 0 4px 12px rgba(0,0,0,.25);
        }

        div[data-testid="stMetricLabel"] {
            color: #AAB3C5;
            font-weight: 600;
        }

        div[data-testid="stMetricValue"] {
            color: white;
            font-size: 2rem;
            font-weight: 700;
        }

        /* ==================================================
           BUTTONS
        ================================================== */

        .stButton > button {
            width: 100%;
            height: 48px;
            border-radius: 12px;
            font-weight: 600;
            transition: all .2s ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
        }

        /* ==================================================
           INPUTS
        ================================================== */

        .stTextInput input {
            height: 48px;
            border-radius: 12px;
        }

        /* ==================================================
           ALERTS
        ================================================== */

        div[data-testid="stAlert"] {
            border-radius: 12px;
        }

        /* ==================================================
           CONTAINERS
        ================================================== */

        div[data-testid="stVerticalBlock"] {
            gap: 1rem;
        }

        div[data-testid="stHorizontalBlock"] {
            gap: 1rem;
        }

        /* ==================================================
           EXPANDERS
        ================================================== */

        .streamlit-expanderHeader {
            font-weight: 600;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )