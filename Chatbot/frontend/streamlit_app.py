import streamlit as st

from components.url_input import render_url_input
from components.chat_ui import render_chat_ui
from components.status_panel import render_status_panel

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Website Chatbot",
    page_icon="🤖",
    layout="wide"
)

# -------------------------------
# Session State Initialization
# -------------------------------
if "website_indexed" not in st.session_state:
    st.session_state.website_indexed = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "status" not in st.session_state:
    st.session_state.status = "idle"  # idle | indexing | ready | error

# -------------------------------
# App Header
# -------------------------------
st.title("🤖 Website-Based AI Chatbot")
st.caption("Ask questions strictly based on the provided website content")

# -------------------------------
# Layout
# -------------------------------
left_col, right_col = st.columns([1, 2])

with left_col:
    render_url_input()
    render_status_panel()

with right_col:
    render_chat_ui()