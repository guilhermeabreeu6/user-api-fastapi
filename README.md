# User API FastAPI

API simples de usuários construída com FastAPI.

## Visão geral

O projeto expõe endpoints para verificar o status da API, criar usuários e listar usuários em memória.

## Funcionalidades

- `GET /health`: retorna status de saúde do serviço
- `POST /users`: cria um usuário com `name` e `email`
- `GET /users`: lista todos os usuários criados durante a execução

## Requisitos

- Python 3.11+ (o projeto foi testado com Python 3.13)
- Virtual environment (recomendado)

## Instalação

No diretório do projeto:

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Executando a API

Use o `uvicorn` a partir da raiz do projeto:

```powershell
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

A aplicação ficará disponível em `http://127.0.0.1:8000`.

## Endpoints

### Health

```http
GET /health
```

Resposta:

```json
{
  "status": "ok"
}
```

### Criar usuário

```http
POST /users
Content-Type: application/json

{
  "name": "Guilherme",
  "email": "gui@email.com"
}
```

Resposta:

```json
{
  "id": 1,
  "name": "Guilherme",
  "email": "gui@email.com"
}
```

### Listar usuários

```http
GET /users
```

Resposta:

```json
[
  {
    "id": 1,
    "name": "Guilherme",
    "email": "gui@email.com"
  }
]
```

## Testes

Execute os testes com:

```powershell
.\venv\Scripts\python.exe -m pytest -q
```

## Observações

- O armazenamento de usuários é em memória; ao reiniciar o servidor os dados são perdidos.
- O projeto usa `pydantic[email]` para validação de e-mail.
