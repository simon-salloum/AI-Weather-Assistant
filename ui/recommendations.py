import streamlit as st


CATEGORY_INFO = {
    "clothing": ("👕", "Clothing"),
    "health": ("❤️", "Health"),
    "travel": ("🚗", "Travel"),
    "activities": ("🏃", "Activities"),
}


def recommendation_card(icon, title, items):
    with st.container(border=True):

        st.markdown(f"### {icon} {title}")

        if not items:
            st.caption("No recommendations available.")
            return

        for item in items:
            st.markdown(f"✅ {item}")


def render_recommendations(recommendations):
    """
    Render AI recommendations.
    """

    st.subheader("💡 AI Recommendations")

    row1 = st.columns(2)
    row2 = st.columns(2)

    categories = [
        "clothing",
        "health",
        "travel",
        "activities",
    ]

    rows = [row1, row1, row2, row2]

    for i, category in enumerate(categories):

        icon, title = CATEGORY_INFO[category]

        with rows[i][i % 2]:

            recommendation_card(
                icon,
                title,
                recommendations.get(category, []),
            )