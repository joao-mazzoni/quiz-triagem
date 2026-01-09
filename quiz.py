import streamlit as st

st.title("Quiz com Triagem de Email e Senha")

# --- Inicializando variáveis de estado ---
if "passou_email" not in st.session_state:
    st.session_state.passou_email = False
if "senha" not in st.session_state:
    st.session_state.senha = ""
if "acesso" not in st.session_state:
    st.session_state.acesso = False

# --- Cadastro e confirmação de email ---
if not st.session_state.passou_email:
    nome = st.text_input("Digite seu nome", key="nome_cadastro")
    email = st.text_input("Digite seu email", key="email_cadastro")
    confirma_email = st.radio(f"Você confirma este email: {email}?", ("sim", "não"), key="confirma_email")

    if st.button("Confirmar cadastro", key="btn_confirmar_email"):
        if confirma_email == "sim" and nome and email:
            st.session_state.passou_email = True
            st.success(f"Email confirmado! Olá {nome}!")
        elif confirma_email == "não":
            refazer = st.radio("Deseja refazer o cadastro?", ("sim", "não"), key="refazer_email")
            if refazer == "não":
                st.warning("Seguindo para a triagem com senha...")
                st.session_state.passou_email = True
        else:
            st.error("Por favor, preencha nome e email corretamente.")

# --- Cadastro da senha ---
if st.session_state.passou_email and not st.session_state.acesso:
    if st.session_state.senha == "":
        st.session_state.senha = st.text_input("Crie sua senha", type="password", key="senha_criada")

    st.write("Agora digite sua senha para acessar o quiz:")
    tentativa = st.text_input("Senha de acesso", type="password", key="senha_tentativa")
    
    if st.button("Iniciar Quiz", key="btn_entrar"):
        if tentativa == st.session_state.senha:
            st.session_state.acesso = True
            st.success("Senha correta! Triagem aprovada, você pode acessar o quiz!")
        else:
            st.error("Senha incorreta!")
            refazer_senha = st.radio("Deseja tentar novamente?", ("sim", "não"), key="refazer_senha")
            if refazer_senha == "não":
                st.warning("Encerrando triagem.")
