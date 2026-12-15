
import streamlit as st

from orchestrator import executar_workflow

st.set_page_config(
    page_title="AI Commercial Workflow",
    page_icon="🤖",
    layout="wide"
)

st.title("AI Commercial Workflow")

st.caption(
    "Orquestração inteligente de atendimento comercial com IA local"
)

with st.sidebar:
    st.header("Sobre o projeto")
    st.write("Modelo: Qwen 2.5 3B")
    st.write("Motor de IA: Ollama")
    st.write("Orquestração: Python")
    st.write("Ambiente: Local")

    st.divider()

    st.info(
        "Arquitetura inspirada no AWS Step Functions, "
        "adaptada para execução local."
    )

mensagem = st.text_area(
    "Mensagem do cliente",
    placeholder="Gostaria de um orçamento para um congresso...",
    height=150
)

if st.button(
    "Executar workflow",
    type="primary",
    use_container_width=True
):
    if not mensagem.strip():
        st.warning("Digite uma mensagem.")
    else:
        try:
            with st.spinner("Processando workflow..."):
                st.session_state["resultado"] = executar_workflow(
                    mensagem
                )
        except Exception as erro:
            st.session_state.pop("resultado", None)
            st.error(f"Erro durante a execução: {erro}")

if "resultado" in st.session_state:
    resultado = st.session_state["resultado"]

    st.divider()
    st.subheader("Resultado da execução")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Categoria",
        resultado["categoria"].capitalize()
    )

    col2.metric(
        "Prioridade",
        resultado["prioridade"].capitalize()
    )

    col3.metric(
        "Tempo de execução",
        f'{resultado["tempo_execucao"]} s'
    )

    st.subheader("Histórico do workflow")

    for etapa in resultado["historico"]:
        st.success(f"Concluído: {etapa}")

    st.subheader("Resposta gerada")
    st.info(resultado["resposta"])

    with st.expander("Visualizar resultado JSON"):
        st.json(resultado)

    if st.button("Limpar resultado"):
        del st.session_state["resultado"]
        st.rerun()
