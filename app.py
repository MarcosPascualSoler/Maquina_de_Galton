"""Galton Lab — máquina de Galton interactiva para Streamlit."""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Máquina de Galton", page_icon="⚗️", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""
<style>
.block-container{max-width:1220px;padding-top:1rem;padding-bottom:1rem}
[data-testid="stHeader"]{background:transparent}
</style>
""", unsafe_allow_html=True)
components.html(Path(__file__).with_name("galton.html").read_text(encoding="utf-8"), height=1080, scrolling=True)
