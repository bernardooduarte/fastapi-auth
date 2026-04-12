# FastAPI Auth API

API de estudo desenvolvida com FastAPI para praticar autenticação, documentação OpenAPI/Swagger e modelagem com Pydantic e SQLModel.

## Visão geral

Este projeto implementa uma API simples de cadastro e login de usuários com JWT, persistência em PostgreSQL e inicialização automática do banco e das tabelas na inicialização da aplicação.

## Tecnologias

- FastAPI
- Uvicorn
- SQLModel
- PostgreSQL
- Passlib com bcrypt
- python-jose
- python-dotenv

## Funcionalidades

- Registro de usuário com validação de e-mail e senha
- Login com geração de token JWT
- Hash de senha com bcrypt
- Criação automática do banco de dados e tabelas na inicialização
- Documentação interativa em Swagger e ReDoc

## Estrutura do projeto

- `app/main.py`: ponto de entrada da aplicação
- `app/database.py`: configuração do banco e sessão
- `app/routes/`: rotas da API
- `app/controllers/`: camada de controle
- `app/services/`: regras de negócio
- `app/repositories/`: acesso aos dados
- `app/models/`: modelos do banco
- `app/schemas/`: schemas de entrada e saída

## Requisitos

- Python 3.10+ recomendado
- PostgreSQL em execução

## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com as variáveis abaixo:

```env
SECRET_KEY=sua_chave_secreta_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=postgresql+psycopg2://usuario:senha@localhost:5432/fastapi_api
```

## Instalação

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Execução

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em:

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

## Endpoints

### `GET /`

Retorna uma mensagem simples de status da aplicação.

Resposta:

```json
{
	"message": "FastAPI API"
}
```

### `POST /auth/register`

Cria um novo usuário.

Exemplo de corpo:

```json
{
	"username": "bernardooduarte",
	"email": "bernardo@teste.com",
	"password": "senhaSegura123"
}
```

### `POST /auth/login`

Autentica o usuário e retorna um token JWT.

Esse endpoint recebe `form-data` com os campos:

- `username`
- `password`

## Exemplo de uso

1. Registre um usuário em `/auth/register`.
2. Faça login em `/auth/login`.
3. Use o token retornado nas próximas requisições autenticadas.

## Observações

- O banco configurado no projeto é `fastapi_api`.
- Se ele não existir, a aplicação tenta criá-lo na inicialização.
- O projeto foi montado com foco educacional e pode ser expandido para catálogo, carrinho e pedidos.
