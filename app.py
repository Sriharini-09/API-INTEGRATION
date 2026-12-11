
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import json

st.set_page_config(
    page_title="Weather App",
    layout="wide"
)

html = Path("index.html").read_text(encoding="utf-8")
css = Path("style.css").read_text(encoding="utf-8")
js = Path("script.js").read_text(encoding="utf-8")

api_key = st.secrets["OPENWEATHER_API_KEY"]

js = js.replace(
    "let API_KEY = ;",
    "let API_KEY = " + json.dumps(api_key) + ";"
)

html = html.replace(
    '<link rel="stylesheet" href="style.css">',
    "<style>" + css + "</style>"
)

html = html.replace(
    '<script src="script.js"></script>',
    "<script>" + js + "</script>"
)

components.html(
    html,
    height=750,
    scrolling=True
)
