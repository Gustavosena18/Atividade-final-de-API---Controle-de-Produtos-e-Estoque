import streamlit as st 
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="produtos", layout="wide")

st.title("Gerenciador de produtos")

manu = st.sidebar.radio("menu",
["estoque", "Cadrastrea produtos", "excluir produtos"]                       
)