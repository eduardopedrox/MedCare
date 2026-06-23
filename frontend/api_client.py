"""
Cliente da API MedCare Senes.

Defina a variável de ambiente API_BASE_URL apontando para o backend
(ex.: http://localhost:8123 em dev, ou a URL do Railway em produção).
"""
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8123")


class ApiError(Exception):
    def __init__(self, mensagem: str):
        self.mensagem = mensagem
        super().__init__(mensagem)


def _tratar_resposta(resp: httpx.Response) -> dict:
    if resp.status_code >= 400:
        try:
            detalhe = resp.json().get("detail", "Ocorreu um erro inesperado.")
        except Exception:
            detalhe = "Ocorreu um erro inesperado."
        raise ApiError(detalhe)
    return resp.json()


def cadastrar(payload: dict) -> dict:
    with httpx.Client(timeout=15) as client:
        resp = client.post(f"{API_BASE_URL}/auth/cadastro", json=payload)
        return _tratar_resposta(resp)


def login(email: str, senha: str) -> dict:
    with httpx.Client(timeout=15) as client:
        resp = client.post(f"{API_BASE_URL}/auth/login", json={"email": email, "senha": senha})
        return _tratar_resposta(resp)


def listar_medicamentos(token: str) -> list:
    with httpx.Client(timeout=15) as client:
        resp = client.get(f"{API_BASE_URL}/idoso/medicamentos", headers={"Authorization": f"Bearer {token}"})
        return _tratar_resposta(resp)


def listar_historico(token: str) -> list:
    with httpx.Client(timeout=15) as client:
        resp = client.get(f"{API_BASE_URL}/idoso/historico", headers={"Authorization": f"Bearer {token}"})
        return _tratar_resposta(resp)


def listar_profissionais_disponiveis() -> list:
    with httpx.Client(timeout=15) as client:
        resp = client.get(f"{API_BASE_URL}/idoso/profissionais-disponiveis")
        return _tratar_resposta(resp)


def listar_documentos(token: str) -> list:
    with httpx.Client(timeout=15) as client:
        resp = client.get(
            f"{API_BASE_URL}/idoso/documentos",
            headers={"Authorization": f"Bearer {token}"},
        )
        return _tratar_resposta(resp)
