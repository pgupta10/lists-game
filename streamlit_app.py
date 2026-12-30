from pathlib import Path
import streamlit as st

st.set_page_config(page_title="The List Game", layout="wide")
page = (Path(__file__).parent / "game.html").read_text(encoding="utf-8")
st.iframe(page, height=900)
