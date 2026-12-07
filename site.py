import pandas as pd 
import streamlit as st
import streamlit_authenticator as stauth
from models import Usuario, session
from streamlit_authenticator.utilities.exceptions import CredentialsError, LoginError

usuarios = session.query(Usuario).all()

credenciais = {"usernames": {
    u.email: {"name": u.nome ,"password": u.senha}
} for u in usuarios} 

authenticator = stauth.Authenticate(credenciais, "Hash_CO", "JKLhjdlsahy09", cookie_expiry_days=30)

def login(authenticator):

    if st.session_state.get("authentication_status") is True:
        return (
            True,
            st.session_state.get("name"),
            st.session_state.get("username"),
        )
    
    try:
        authenticator.login(location="main")
    except (LoginError, CredentialsError):
        st.error("E-mail ou palavra-passe incorretos.")
        return False, None, None
    
    status = st.session_state.get("authentication_status")

    if status is False:
        st.error("Usuário ou senha incorretos.")
        return False, None, None
    elif status is None:
        st.warning("Por favor, insira seu e-mail e senha.")
        return False, None, None
    elif status is True:
        nome = st.session_state.get("name")
        username = st.session_state.get("username")
        return True, nome, username

    


def logout():
    authenticator.logout()


logado, nome, username = login(authenticator)

if logado:
    pessoa = session.query(Usuario).filter_by(email=username).first()
    admin = pessoa.admin

    if admin == 1:
        pg = st.navigation({"Home": [st.Page("hash_CO.py", title="Hash&CO")],
                       "Dashboard": [st.Page("dashboard.py", title="Dashboard"), st.Page("indicador.py", title="Indicadores")],
                       "Conta": [st.Page(logout, title="Sair"), st.Page("criar_conta.py", title='Criar Conta')]})
    else:
        pg = st.navigation({"Home": [st.Page("hash_CO.py", title="Hash&CO")],
                               "Dashboard": [st.Page("dashboard.py", title="Dashboard"), st.Page("indicador.py", title="Indicadores")],
                               "Conta": [st.Page(logout, title="Sair")]})
    pg.run()