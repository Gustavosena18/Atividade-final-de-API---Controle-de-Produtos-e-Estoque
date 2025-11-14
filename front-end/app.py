import streamlit as st 
import requests

API_URL = ""

st.set_page_config(page_title="produtos", layout="wide")

st.title("Gerenciador de produtos")

manu = st.sidebar.radio("menu",
["estoque", "Cadrastrea produtos", "excluir produtos"]                       
)