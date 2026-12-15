# Avaliação do sistema

## Testes funcionais

| Cenário | Categoria esperada | Prioridade esperada |
|---|---|---|
| Solicitação de orçamento | Comercial | Média |
| Problema crítico no credenciamento | Técnico | Alta |
| Consulta de funcionalidades | Geral | Baixa |
| Interesse em contratação | Comercial | Média |
| Saudação | Geral | Baixa |

## Testes automatizados

- Roteamento comercial.
- Roteamento técnico.
- Roteamento geral.
- Validação de mensagem vazia.
- Validação de mensagem contendo apenas espaços.
- Propagação de falha de comunicação.

## Métricas de avaliação

- Correção da classificação.
- Correção da prioridade.
- Roteamento adequado.
- Coerência da resposta.
- Tempo de execução.

## Limitações da avaliação

Os testes automatizados utilizam mocks para validar o comportamento do orquestrador. A qualidade das respostas do modelo deve ser avaliada separadamente por meio de testes com mensagens reais ou representativas.