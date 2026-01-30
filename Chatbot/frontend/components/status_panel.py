

import streamlit as st


def render_status_panel():
    st.subheader("📊 Status")

    status = st.session_state.get("status", "idle")

    if status == "idle":
        st.info("Waiting for a website to be indexed.")

    elif status == "indexing":
        st.warning("Indexing in progress. Please wait...")

    elif status == "ready":
        st.success("Website indexed. You can ask questions now.")

    elif status == "error":
        st.error("Something went wrong. Please check the URL and try again.")