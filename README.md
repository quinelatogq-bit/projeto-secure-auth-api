# 🔐 SecureAuth API

API de autenticação segura desenvolvida com foco em boas práticas de backend e segurança.

## 🚀 Funcionalidades

- Cadastro de usuários com hash de senha (bcrypt)
- Login com validação segura
- Autenticação via JWT
- Proteção de rotas com token
- Controle de tentativas de login
- Bloqueio contra ataque de força bruta
- Sistema de logs de segurança

## 🧠 Tecnologias

- Python
- FastAPI
- JWT (python-jose)
- Passlib (bcrypt)

## 🔐 Segurança implementada

- Hash de senha com bcrypt
- Token JWT com expiração
- Proteção contra brute force
- Logs de tentativas de login
- Validação de credenciais

## 📌 Rotas principais

- POST /register
- POST /login
- GET /me

## 🧪 Como rodar

```bash
git clone ...
cd secure-auth-api

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

uvicorn app.main:app --reload
