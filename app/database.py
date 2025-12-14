from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL do banco de dados (SQLite local)
DATABASE_URL = "sqlite:///./tasks.db"

# Cria o engine (canal de comunicação com o banco)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Cria sessões para conversar com o banco
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Classe base para os modelos
Base = declarative_base()
