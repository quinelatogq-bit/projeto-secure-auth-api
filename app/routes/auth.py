from app.core.logger import log_event
from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.security.hash import hash_password, verify_password
from app.security.token import create_access_token, verify_access_token
from app.models.user import fake_db
from app.security.rate_limit import (
    check_login_attempts,
    register_failed_attempt,
    reset_attempts
)

router = APIRouter()
security = HTTPBearer()


@router.post("/register")
def register(username: str, password: str):
    if username in fake_db:
        raise HTTPException(status_code=400, detail="Usuário já existe")

    hashed = hash_password(password)

    fake_db[username] = {
        "username": username,
        "password": hashed
    }

    return {"msg": "Usuário criado com sucesso"}


@router.post("/login")
def login(username: str, password: str):
    if not check_login_attempts(username):
        log_event(f"BLOQUEADO: usuário={username}")
        raise HTTPException(status_code=403, detail="Usuário bloqueado temporariamente")

    if username not in fake_db:
        log_event(f"USUARIO NAO EXISTE: {username}")
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    user = fake_db[username]

    if not verify_password(password, user["password"]):
        register_failed_attempt(username)
        log_event(f"SENHA INCORRETA: {username}")
        raise HTTPException(status_code=401, detail="Senha inválida")

    reset_attempts(username)

    log_event(f"LOGIN SUCESSO: {username}")

    token = create_access_token({"sub": username})

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/me")
def read_me(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    username = verify_access_token(token)

    if username is None:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado")

    user = fake_db.get(username)

    if user is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    return {
        "username": user["username"]
    }
