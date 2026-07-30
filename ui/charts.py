import streamlit as st
import plotly.graph_objects as go


def create_line_chart(x, y, title, y_title):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="lines+markers",
            name=title,
            line=dict(width=3),
        )
    )

    fig.update_layout(
        title=title,
        template="plotly_dark",
        height=350,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Day",
        yaxis_title=y_title,
        showlegend=False,
    )

    return fig


def create_bar_chart(x, y, title, y_title):
    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=x,
            y=y,
            name=title,
        )
    )

    fig.update_layout(
        title=title,
        template="plotly_dark",
        height=350,
        margin=dict(l=20, r=20, t=50, b=20),
        xaxis_title="Day",
        yaxis_title=y_title,
        showlegend=False,
    )

    return fig


def render_charts(daily):
    """
    Render dashboard analytics charts.
    """

    st.subheader("📈 Weather Analytics")

    days = [date[5:] for date in daily["dates"]]

    row1 = st.columns(2)

    with row1[0]:
        st.plotly_chart(
            create_line_chart(
                days,
                daily["highs"],
                "Temperature Trend",
                "°C",
            ),
            use_container_width=True,
        )

    with row1[1]:
        st.plotly_chart(
            create_bar_chart(
                days,
                daily["rain_probability"],
                "Rain Probability",
                "%",
            ),
            use_container_width=True,
        )

    row2 = st.columns(2)

    with row2[0]:
        st.plotly_chart(
            create_line_chart(
                days,
                daily["wind_speed"],
                "Wind Speed",
                "km/h",
            ),
            use_container_width=True,
        )

    with row2[1]:
        st.plotly_chart(
            create_line_chart(
                days,
                daily["uv_index"],
                "UV Index",
                "Index",
            ),
            use_container_width=True,
        )