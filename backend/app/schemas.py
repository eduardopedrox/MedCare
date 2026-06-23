import datetime as dt
from typing import Optional, List
from pydantic import BaseModel, EmailStr, field_validator

from .models import Modalidade


# ---------- CADASTRO / LOGIN ----------

class CadastroRequest(BaseModel):
    nome: str
    telefone: str
    email: EmailStr
    senha: str
    modalidade: Modalidade

    # Campos dinâmicos por modalidade (todos opcionais aqui; validados na rota)
    registro_profissional: Optional[str] = None   # CRM / CRN / CREF
    especialidade: Optional[str] = None
    data_nascimento: Optional[dt.date] = None     # idoso
    ids_idosos_vinculados: Optional[List[int]] = None  # cuidador: idosos sob responsabilidade

    @field_validator("senha")
    @classmethod
    def senha_minima(cls, v):
        if len(v) < 6:
            raise ValueError("A senha deve ter pelo menos 6 caracteres.")
        return v


class LoginRequest(BaseModel):
    email: EmailStr
    senha: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    modalidade: Modalidade
    nome: str
    usuario_id: int


class UsuarioOut(BaseModel):
    id: int
    nome: str
    email: EmailStr
    telefone: str
    modalidade: Modalidade

    class Config:
        from_attributes = True
