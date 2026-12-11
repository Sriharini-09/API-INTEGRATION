import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="API Integration",
    layout="wide"
)

html = Path("index.html").read_text(encoding="utf-8")

components.html(
    html,
    height=750,
    scrolling=True
)
