from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from .database import Base, engine
from .routers import auth, idoso, documentos

# Cria as tabelas automaticamente (para produção real, considere usar Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MedCare Senes API",
    description="API do aplicativo MedCare Senes — cuidado e autonomia para idosos.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrinja em produção
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(idoso.router)
app.include_router(documentos.router)


@app.get("/")
def raiz():
    return {"status": "ok", "app": "MedCare Senes API"}
