# Documentação da arquitetura

## Objetivo

Implementar um sistema local de orquestração de tarefas de atendimento comercial utilizando inteligência artificial.

## Componentes

| Arquivo | Responsabilidade |
|---|---|
| app.py | Interface do usuário |
| classifier.py | Classificação de intenção e prioridade |
| responder.py | Geração de respostas |
| orchestrator.py | Controle da máquina de estados |
| llm.py | Comunicação com o Ollama |
| knowledge.json | Base de conhecimento |
| state-machine.json | Definição do fluxo de execução |
| test_workflow.py | Testes automatizados |

## Fluxo de execução

1. Recebimento da mensagem.
2. Classificação da intenção e prioridade.
3. Seleção do fluxo de atendimento.
4. Geração da resposta.
5. Finalização e apresentação dos resultados.

## Relação com a arquitetura AWS

| Serviço AWS | Implementação local |
|---|---|
| AWS Step Functions | Orquestrador Python |
| AWS Lambda | Funções Python |
| Amazon Bedrock | Ollama |
| Modelo de linguagem na nuvem | Qwen 2.5 3B |
| Histórico de execução | Registro dos estados percorridos |

## Limitações

A máquina de estados implementa um subconjunto dos conceitos do Amazon States Language. Não possui integração real com a AWS, execução distribuída ou mecanismos avançados de recuperação de falhas.

A inteligência artificial é executada localmente utilizando um modelo pré-treinado.