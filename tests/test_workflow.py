
import pytest
from unittest.mock import patch

from orchestrator import executar_workflow


@pytest.mark.parametrize(
    "categoria, prioridade, estado_esperado",
    [
        ("comercial", "media", "AtendimentoComercial"),
        ("tecnico", "alta", "AtendimentoTecnico"),
        ("geral", "baixa", "AtendimentoGeral"),
    ]
)
def test_roteamento(categoria, prioridade, estado_esperado):

    with patch(
        "orchestrator.classificar_mensagem",
        return_value={
            "categoria": categoria,
            "prioridade": prioridade
        }
    ), patch(
        "orchestrator.gerar_resposta",
        return_value="Resposta de teste"
    ):

        resultado = executar_workflow("Mensagem de teste")

        assert resultado["categoria"] == categoria
        assert resultado["prioridade"] == prioridade
        assert estado_esperado in resultado["historico"]
        assert resultado["historico"][-1] == "Finalizar"
        assert resultado["resposta"] == "Resposta de teste"
        assert resultado["tempo_execucao"] >= 0


def test_mensagem_vazia():
    with pytest.raises(ValueError):
        executar_workflow("")


def test_mensagem_com_espacos():
    with pytest.raises(ValueError):
        executar_workflow("   ")


def test_falha_na_comunicacao():
    with patch(
        "orchestrator.classificar_mensagem",
        side_effect=ConnectionError("Ollama indisponível")
    ):
        with pytest.raises(ConnectionError):
            executar_workflow("Mensagem de teste")
