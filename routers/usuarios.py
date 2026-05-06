from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from banco import obter_sessao
from dependencias import obter_usuario_atual, exigir_papeis
from modelos import Usuario, Papel
from esquemas import UsuarioSaida, UsuarioAtualizarPapel

roteador = APIRouter(prefix="/usuarios", tags=["Usuários"])

apenas_admin = exigir_papeis(Papel.admin)


@roteador.get("/eu", response_model=UsuarioSaida)
def meu_perfil(usuario: Usuario = Depends(obter_usuario_atual)):
    return usuario


@roteador.get("/", response_model=list[UsuarioSaida])
def listar_usuarios(
    db: Session = Depends(obter_sessao),
    _: Usuario = Depends(apenas_admin),
):
    return db.query(Usuario).all()


@roteador.put("/{usuario_id}/papel", response_model=UsuarioSaida)
def atualizar_papel(
    usuario_id: int,
    dados: UsuarioAtualizarPapel,
    db: Session = Depends(obter_sessao),
    atual: Usuario = Depends(apenas_admin),
):
    if usuario_id == atual.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é possível alterar o próprio papel",
        )
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    usuario.papel = dados.papel
    db.commit()
    db.refresh(usuario)
    return usuario


@roteador.delete("/{usuario_id}", status_code=204)
def remover_usuario(
    usuario_id: int,
    db: Session = Depends(obter_sessao),
    atual: Usuario = Depends(apenas_admin),
):
    if usuario_id == atual.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é possível remover a própria conta",
        )
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    db.delete(usuario)
    db.commit()
