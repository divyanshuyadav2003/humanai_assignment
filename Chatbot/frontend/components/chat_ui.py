import streamlit as st


def render_chat_ui():
    st.subheader("💬 Chat")

    if not st.session_state.get("website_indexed", False):
        st.info("Please index a website before asking questions.")
        return

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    user_input = st.chat_input("Ask a question about the website...")

    if user_input:
        # Add user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        # Mock assistant response (backend will replace this)
        assistant_response = (
            "This is a placeholder response. "
            "The backend will provide answers based on the indexed website."
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        with st.chat_message("assistant"):
            st.markdown(assistant_response)
