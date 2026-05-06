from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from passlib.context import CryptContext

CHAVE_SECRETA = "troque-esta-chave-em-producao"
ALGORITMO = "HS256"
EXPIRACAO_MINUTOS = 60

contexto_senha = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verificar_senha(senha: str, hash: str) -> bool:
    return contexto_senha.verify(senha, hash)


def gerar_hash_senha(senha: str) -> str:
    return contexto_senha.hash(senha)


def criar_token(dados: dict) -> str:
    payload = dados.copy()
    expiracao = datetime.now(timezone.utc) + timedelta(minutes=EXPIRACAO_MINUTOS)
    payload.update({"exp": expiracao})
    return jwt.encode(payload, CHAVE_SECRETA, algorithm=ALGORITMO)


def decodificar_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, CHAVE_SECRETA, algorithms=[ALGORITMO])
    except JWTError:
        return None
