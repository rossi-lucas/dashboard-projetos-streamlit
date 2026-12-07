from models import Usuario, session
import streamlit_authenticator as stauth

senha_criptografada = stauth.Hasher.hash("")

usuario = Usuario(nome="", senha=senha_criptografada, email="", admin=True)

session.add(usuario)
session.commit()