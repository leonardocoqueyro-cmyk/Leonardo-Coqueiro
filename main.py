from fastapi import FastAPI
from banco import motor
from modelos import Base
from routers import autenticacao, usuarios, recursos

Base.metadata.create_all(bind=motor)

app = FastAPI(
    title="Sistema de Controle de Acesso",
    description="API com controle de acesso baseado em papéis (RBAC): admin, editor e visualizador.",
    version="1.0.0",
)

app.include_router(autenticacao.roteador)
app.include_router(usuarios.roteador)
app.include_router(recursos.roteador)


@app.get("/", tags=["Raiz"])
def raiz():
    return {"mensagem": "Sistema de Controle de Acesso — bem-vindo!"}
