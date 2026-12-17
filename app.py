from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Geoportal CAIS Tabatinga", page_icon=":material/map:", layout="wide")

# o mapa ocupa a tela inteira
st.markdown(
    """<style>
    header[data-testid="stHeader"], footer {display: none}
    [data-testid="stMainBlockContainer"] {padding: 0; max-width: none}
    [data-testid="stVerticalBlock"] {gap: 0}
    [data-testid="stMain"] {overflow: hidden}
    iframe {height: 100dvh !important; display: block}
    </style>""",
    unsafe_allow_html=True,
)

# a chave da Esri fica em Settings > Secrets do Streamlit, nunca no GitHub
try:
    chave = st.secrets.get("CHAVE_ESRI", "")
except FileNotFoundError:
    chave = ""

geoportal = components.declare_component("geoportal", path=str(Path(__file__).parent / "geoportal"))
geoportal(chave=chave, key="mapa", default=None)
