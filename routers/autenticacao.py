from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from banco import obter_sessao
from autenticacao import verificar_senha, gerar_hash_senha, criar_token
from modelos import Usuario
from esquemas import UsuarioCriar, UsuarioSaida, Token

roteador = APIRouter(prefix="/auth", tags=["Autenticação"])


@roteador.post("/registrar", response_model=UsuarioSaida, status_code=201)
def registrar(dados: UsuarioCriar, db: Session = Depends(obter_sessao)):
    if db.query(Usuario).filter(Usuario.email == dados.email).first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="E-mail já cadastrado",
        )
    usuario = Usuario(
        email=dados.email,
        senha_hash=gerar_hash_senha(dados.senha),
        papel=dados.papel,
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario


@roteador.post("/login", response_model=Token)
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(obter_sessao),
):
    usuario = db.query(Usuario).filter(Usuario.email == form.username).first()
    if not usuario or not verificar_senha(form.password, usuario.senha_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not usuario.ativo:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Conta desativada",
        )
    token = criar_token({"sub": usuario.email, "papel": usuario.papel.value})
    return Token(access_token=token)
