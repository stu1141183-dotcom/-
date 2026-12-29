from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Fire Lion Rush", page_icon="🔥", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background: #130e15; }
[data-testid="stHeader"], #MainMenu, footer { visibility: hidden; }
.block-container { max-width: 1080px; padding: 0.5rem 0.6rem 0 !important; }
iframe { border: 0; }
</style>
""", unsafe_allow_html=True)
game = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
components.html(game, height=870, scrolling=True)
