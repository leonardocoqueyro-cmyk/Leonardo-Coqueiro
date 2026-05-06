from sqlalchemy import Column, Integer, String, Boolean, Enum as SAEnum
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()


class Papel(str, enum.Enum):
    admin = "admin"
    editor = "editor"
    visualizador = "visualizador"


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    senha_hash = Column(String, nullable=False)
    papel = Column(SAEnum(Papel), default=Papel.visualizador, nullable=False)
    ativo = Column(Boolean, default=True)
