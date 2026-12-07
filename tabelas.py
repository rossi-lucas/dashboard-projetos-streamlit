import pandas as pd
import streamlit as st
@st.cache_data
def carregar_dados():
    tabela = pd.read_excel("base.xlsx")
    return tabela

