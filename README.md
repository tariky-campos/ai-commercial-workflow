# AI Commercial Workflow

Sistema de orquestração inteligente de atendimento comercial utilizando inteligência artificial local, inspirado na arquitetura do AWS Step Functions.

## Sobre o projeto

Este projeto foi desenvolvido como parte de um desafio prático da DIO, com o objetivo de explorar conceitos de orquestração de serviços, máquinas de estados, automação de processos e inteligência artificial.

A solução utiliza um Small Language Model (SLM) executado localmente para classificar mensagens, identificar prioridades e gerar respostas personalizadas, sem depender de APIs comerciais de inteligência artificial.

## Funcionalidades

- Classificação automática de mensagens.
- Identificação de prioridade: alta, média ou baixa.
- Roteamento condicional de atendimento.
- Geração de respostas utilizando IA local.
- Base de conhecimento estruturada em JSON.
- Histórico das etapas de execução.
- Monitoramento do tempo de processamento.
- Interface interativa.
- Testes automatizados.

## Tecnologias utilizadas

- Python
- Streamlit
- Ollama
- Qwen 2.5 3B
- JSON
- Requests
- Pytest
- Git e GitHub

## Arquitetura

O sistema utiliza uma máquina de estados definida em JSON, inspirada no Amazon States Language, para controlar o fluxo de execução.

```mermaid
flowchart TD
    A[Mensagem do cliente] --> B[Classificação com IA]
    B --> C{Categoria}
    C -->|Comercial| D[Atendimento comercial]
    C -->|Técnico| E[Atendimento técnico]
    C -->|Geral| F[Atendimento geral]
    D --> G[Geração da resposta]
    E --> G
    F --> G
    G --> H[Resultado final]
```

## Demonstração

### Atendimento comercial

![Atendimento comercial](assets/screenshots/atendimento-comercial.png)

### Atendimento técnico

![Atendimento técnico](assets/screenshots/atendimento-tecnico.png)

### Atendimento geral

![Atendimento geral](assets/screenshots/atendimento-geral.png)

## Como executar

### Pré-requisitos

- Python
- Git
- Ollama

Clone o repositório:

```bash
git clone https://github.com/tariky-campos/ai-commercial-workflow.git
cd ai-commercial-workflow
```

Crie o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Baixe o modelo:

```bash
ollama pull qwen2.5:3b
```

Certifique-se de que o Ollama esteja em execução e inicie a aplicação:

```bash
python -m streamlit run src/app.py
```

Acesse http://localhost:8501.

## Testes automatizados

```bash
PYTHONPATH=src python -m pytest tests/ -v
```

Os testes verificam o roteamento das mensagens, a validação das entradas e o comportamento diante de falhas de comunicação, utilizando respostas simuladas do modelo.

## Considerações

O projeto representa uma adaptação local dos conceitos do AWS Step Functions e Amazon Bedrock. Não utiliza serviços reais da AWS.

O modelo utilizado é pré-treinado e não passou por fine-tuning. As respostas geradas podem apresentar limitações e devem ser avaliadas antes de sua utilização em ambientes comerciais reais.

## Trabalhos futuros

- Integração com serviços de e-mail.
- Controle automatizado de follow-ups.
- Persistência do histórico de atendimento.
- Integração com sistemas CRM.
- Fine-tuning de modelos de linguagem.
- Avaliação quantitativa da classificação.

## Autor

**Tariky Rodrigues**

Estudante de Ciência da Computação na Universidade Federal de Viçosa (UFV).

Projeto desenvolvido para fins educacionais, com foco em inteligência artificial, automação e arquitetura de software.