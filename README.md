# Exercício 4.2 — Servidor MCP local

## Objetivo

Implementar um servidor MCP (Model Context Protocol) que
disponibiliza ferramentas para criação e consulta de tarefas,
consumindo a API REST desenvolvida no exercício 4.1.

## Tecnologias utilizadas

- Python
- MCP 2.2.0
- HTTPX
- FastAPI (exercício 4.1)
- Uvicorn

## Ferramentas disponibilizadas

| Ferramenta | Função | Endpoint |
|---|---|---|
| criar_tarefa | Criar uma tarefa | POST /tarefas |
| listar_tarefas | Consultar as tarefas | GET /tarefas |

## Como executar

### 1. Iniciar a API do exercício 4.1

No diretório do exercício 4.1:

```bash
python -m uvicorn app.main:app --port 8000
```

### 2. Instalar as dependências do exercício 4.2

Em outro terminal, no diretório do exercício 4.2:

```bash
python -m pip install -r requirements.txt
```

### 3. Executar o cliente de teste

```bash
python cliente_teste.py
```

O cliente inicializa o servidor MCP via stdio, identifica
as ferramentas disponíveis, cria uma tarefa e consulta
a lista de tarefas, retornando os resultados em JSON.

## Validação

Com a API do exercício 4.1 em execução:

```bash
autograde validar 4.2
```

## Reflexão — O que o MCP escondeu?

O MCP abstraiu os detalhes da comunicação HTTP, permitindo
que o agente crie e consulte tarefas sem precisar conhecer
a URL da API, os métodos HTTP ou a estrutura das requisições.