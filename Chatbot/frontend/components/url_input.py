

import streamlit as st


def render_url_input():
    st.subheader("🌐 Website URL")

    url = st.text_input(
        label="Enter website URL",
        placeholder="https://example.com",
        key="website_url"
    )

    index_button = st.button("📥 Index Website")

    if index_button:
        if not url or not url.startswith(("http://", "https://")):
            st.session_state.status = "error"
            st.error("Please enter a valid website URL.")
            return

        # Mock indexing process (backend will replace this later)
        st.session_state.status = "indexing"
        st.session_state.website_indexed = False

        with st.spinner("Crawling and indexing website..."):
            import time
            time.sleep(2)

        st.session_state.status = "ready"
        st.session_state.website_indexed = True
        st.success("Website indexed successfully. You can now ask questions.")