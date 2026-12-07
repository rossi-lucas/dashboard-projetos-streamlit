import streamlit as st
from gender_guesser_br import Genero

nome = st.session_state.get("name")

def saudacao_por_nome(nome_completo: str) -> str:
    if not nome_completo or not nome_completo.strip():
        return "Bem-vindo(a)"

    primeiro_nome = nome_completo.strip().split()[0]

    try:
        resultado = Genero(primeiro_nome)()
    except Exception:
        resultado = None

    if resultado == "feminino":
        return "Bem-vinda"
    if resultado == "masculino":
        return "Bem-vindo"

    if primeiro_nome.lower().endswith("a"):
        return "Bem-vinda"
    return "Bem-vindo"

esquerda, direita = st.columns([1, 1.5])

with esquerda:
    st.title('Hash&CO')
    st.write(f" ### {saudacao_por_nome(nome)}, {nome}")

    dashboard = st.button("Dashboard")
    indicador = st.button("Indicador")

with direita:
    container = st.container(border=True)
    container.image(r"imagens\imagens\time-comunidade.webp")

if dashboard:
    st.switch_page("dashboard.py")
if indicador:
    st.switch_page("indicador.py")
