"""
Configuração do banco de dados.

- Em produção (Railway), defina a variável de ambiente DATABASE_URL apontando
  para o Postgres (Railway gera isso automaticamente quando você adiciona o
  plugin PostgreSQL ao projeto).
- Localmente, se DATABASE_URL não existir, cai para um arquivo SQLite
  (medcare.db) — assim você roda o projeto sem precisar instalar Postgres.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./medcare.db")

# Railway às vezes entrega a URL como "postgres://", o SQLAlchemy 2.x exige "postgresql://"
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
