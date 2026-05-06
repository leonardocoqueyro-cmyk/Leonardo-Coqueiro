from fastapi import APIRouter, Depends
from dependencias import obter_usuario_atual, exigir_papeis
from modelos import Usuario, Papel

roteador = APIRouter(prefix="/recursos", tags=["Recursos"])


@roteador.get("/publico")
def recurso_publico(usuario: Usuario = Depends(obter_usuario_atual)):
    return {
        "mensagem": f"Olá, {usuario.email}! Você tem acesso ao conteúdo público.",
        "papel": usuario.papel,
    }


@roteador.get("/edicao")
def recurso_edicao(
    usuario: Usuario = Depends(exigir_papeis(Papel.editor, Papel.admin)),
):
    return {
        "mensagem": "Você pode criar e editar conteúdo.",
        "papel": usuario.papel,
    }


@roteador.get("/admin")
def recurso_admin(
    usuario: Usuario = Depends(exigir_papeis(Papel.admin)),
):
    return {
        "mensagem": "Área administrativa. Acesso total concedido.",
        "papel": usuario.papel,
    }
