from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from banco import obter_sessao
from autenticacao import decodificar_token
from modelos import Usuario, Papel

oauth2_esquema = OAuth2PasswordBearer(tokenUrl="/auth/login")


def obter_usuario_atual(
    token: str = Depends(oauth2_esquema),
    db: Session = Depends(obter_sessao),
) -> Usuario:
    erro_credenciais = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = decodificar_token(token)
    if payload is None:
        raise erro_credenciais
    email: str = payload.get("sub")
    if email is None:
        raise erro_credenciais
    usuario = db.query(Usuario).filter(Usuario.email == email).first()
    if usuario is None or not usuario.ativo:
        raise erro_credenciais
    return usuario


def exigir_papeis(*papeis: Papel):
    def verificador(usuario: Usuario = Depends(obter_usuario_atual)) -> Usuario:
        if usuario.papel not in papeis:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Acesso negado. Requer papel: {[p.value for p in papeis]}",
            )
        return usuario

    return verificador
