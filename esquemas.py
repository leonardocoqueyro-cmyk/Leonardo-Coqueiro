from pydantic import BaseModel, EmailStr
from modelos import Papel


class UsuarioCriar(BaseModel):
    email: EmailStr
    senha: str
    papel: Papel = Papel.visualizador


class UsuarioSaida(BaseModel):
    id: int
    email: EmailStr
    papel: Papel
    ativo: bool

    class Config:
        from_attributes = True


class UsuarioAtualizarPapel(BaseModel):
    papel: Papel


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class DadosToken(BaseModel):
    email: str | None = None
