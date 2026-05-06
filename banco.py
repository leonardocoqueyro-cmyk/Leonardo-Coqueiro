from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

BANCO_URL = "sqlite:///./acesso.db"

motor = create_engine(BANCO_URL, connect_args={"check_same_thread": False})
SessaoLocal = sessionmaker(autocommit=False, autoflush=False, bind=motor)


def obter_sessao():
    db = SessaoLocal()
    try:
        yield db
    finally:
        db.close()
