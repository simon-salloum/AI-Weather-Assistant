import streamlit as st


def render_chat(weather, weather_score, recommendations, ask_ai):
    """
    Render AI chat interface.
    """

    st.subheader("🤖 Ask the AI")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display conversation
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.text_input(
    "Ask anything about today's weather..."
)

    if prompt:

        # User message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        # AI response
        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = ask_ai(
                    weather,
                    weather_score,
                    recommendations,
                    prompt,
                )

            st.markdown(response)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response,
            }
        )

    st.divider()

    if st.button("🗑 Clear Conversation"):

        st.session_state.messages = []

        st.rerun()