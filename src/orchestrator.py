import json
import time
from pathlib import Path

from classifier import classificar_mensagem
from responder import gerar_resposta

BASE_DIR = Path(__file__).resolve().parent.parent

with open(
    BASE_DIR / "workflows" / "state-machine.json",
    encoding="utf-8"
) as arquivo:
    workflow = json.load(arquivo)


def executar_workflow(mensagem):
    if not mensagem.strip():
        raise ValueError("A mensagem não pode estar vazia.")

    inicio = time.perf_counter()

    dados = {"mensagem": mensagem}
    historico = []

    estado_atual = workflow["StartAt"]

    while True:
        estado = workflow["States"][estado_atual]
        tipo = estado["Type"]

        historico.append(estado_atual)

        if tipo == "Task":

            if estado_atual == "ClassificarMensagem":
                classificacao = classificar_mensagem(mensagem)
                dados.update(classificacao)

            elif estado_atual in [
                "AtendimentoComercial",
                "AtendimentoTecnico",
                "AtendimentoGeral"
            ]:
                dados["resposta"] = gerar_resposta(
                    mensagem,
                    dados["categoria"],
                    dados["prioridade"]
                )

            else:
                raise ValueError("Tarefa desconhecida")

            estado_atual = estado["Next"]

        elif tipo == "Choice":
            proximo_estado = estado["Default"]

            for escolha in estado["Choices"]:
                variavel = escolha["Variable"].removeprefix("$.")

                if dados.get(variavel) == escolha["StringEquals"]:
                    proximo_estado = escolha["Next"]
                    break

            estado_atual = proximo_estado

        elif tipo == "Succeed":
            break

        else:
            raise ValueError("Tipo de estado desconhecido")

    dados["historico"] = historico
    dados["tempo_execucao"] = round(
        time.perf_counter() - inicio, 2
    )

    return dados