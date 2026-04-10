# 🔐 Secure Auth API

API de autenticação segura desenvolvida com *FastAPI, focada em **boas práticas de backend, segurança e escalabilidade*.

Este projeto simula um sistema real de autenticação utilizado em aplicações modernas.

---

## 🚀 Visão do Projeto

A Secure Auth API foi construída para demonstrar:

- Implementação de autenticação segura
- Proteção contra ataques comuns (brute force)
- Uso de tokens JWT para controle de acesso
- Estrutura backend organizada e escalável
- Deploy containerizado com Docker

---

## 🧠 Arquitetura

O projeto segue separação por responsabilidade:

app/
├── main.py          # Inicialização da aplicação
├── routes/          # Endpoints da API
├── security/        # Autenticação, hash, JWT e proteção
├── models/          # Simulação de banco de dados
logs/
Dockerfile
requirements.txt
README.md

## ⚙️ Tecnologias

- Python 3.11+
- FastAPI
- Uvicorn
- JWT (python-jose)
- Passlib (bcrypt)
- Docker

---

## 🔒 Funcionalidades

- Cadastro de usuários com hash de senha
- Login com validação segura
- Geração de token JWT
- Proteção de rotas privadas
- Middleware de autenticação
- Rate limit (proteção contra brute force)
- Bloqueio temporário após tentativas inválidas
- Sistema de logs de segurança

---

## 🛡️ Segurança Implementada

- Senhas criptografadas com *bcrypt*
- Token JWT com expiração
- Validação de credenciais
- Limitação de tentativas de login
- Bloqueio automático de usuários
- Registro de logs sensíveis

---

## 📊 Logs de Segurança

Eventos monitorados:

- Login bem-sucedido
- Tentativas inválidas
- Usuários bloqueados

📁 Arquivo:

logs/security.log

---

## 🔑 Fluxo de Autenticação

1. Criar usuário → /register
2. Fazer login → /login
3. Receber token JWT
4. Autorizar no Swagger (botão "Authorize")
5. Acessar rota protegida → /me

---

## 📡 Rotas da API

| Método | Rota       | Descrição                |
|--------|------------|--------------------------|
| POST   | /register  | Cadastro de usuário      |
| POST   | /login     | Autenticação             |
| GET    | /me        | Dados do usuário logado  |

---

## 🐳 Executando com Docker

### Build da imagem

```bash
docker build -t secure-auth-api .
