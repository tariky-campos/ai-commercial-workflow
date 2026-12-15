import json

from llm import consultar_llm

PROMPT = """
Você é um classificador de mensagens comerciais.

Classifique a mensagem em uma categoria:
- comercial
- tecnico
- geral

Classifique também a prioridade:
- alta: problemas críticos ou urgentes
- media: solicitações comerciais ou problemas comuns
- baixa: dúvidas gerais

Responda exclusivamente com um JSON válido,
sem Markdown, seguindo este formato:

{
    "categoria": "comercial",
    "prioridade": "media"
}
"""


def classificar_mensagem(mensagem):
    resposta = consultar_llm(PROMPT, mensagem)

    resposta = resposta.replace("```json", "")
    resposta = resposta.replace("```", "").strip()

    try:
        dados = json.loads(resposta)

        if dados.get("categoria") not in [
            "comercial", "tecnico", "geral"
        ]:
            raise ValueError("Categoria inválida")

        if dados.get("prioridade") not in [
            "alta", "media", "baixa"
        ]:
            raise ValueError("Prioridade inválida")

        return dados

    except (ValueError, AttributeError):
        return {
            "categoria": "geral",
            "prioridade": "media"
        }