import streamlit as st
import streamlit_authenticator as stauth
from models import Usuario, session

with st.form("Cadastro", clear_on_submit=True):
        st.subheader("Criar Conta")

        nome = st.text_input("Nome")
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        confirmar_senha = st.text_input("Confirmar senha", type="password")

        botao = st.form_submit_button("Criar conta")

        senha_criptogafada = stauth.Hasher.hash(senha)

        email_formatado = email.strip().lower()

        if botao:
            if not nome.strip() or not email.strip() or not senha:
                st.warning("Preencha os campos.")
                st.stop()

            if confirmar_senha != senha:
                st.error('As senhas não se coincidem')
                st.stop()

            email_existe = session.query(Usuario).filter_by(email=email_formatado).first()

            if email_existe:
                st.error("E-mail já cadastrado.")
                st.stop()

            try:
                novo_usuario = Usuario(nome=nome, email=email_formatado, senha=senha_criptogafada)
                session.add(novo_usuario)
                session.commit()
                st.success("Novo usuário cadastrado com sucesso")
            except Exception as e:
                session.rollback()
                st.error(f"Erro ao salvar no banco: {e}")


