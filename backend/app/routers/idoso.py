from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models
from ..database import get_db
from ..deps import get_current_user

router = APIRouter(prefix="/idoso", tags=["Idoso"])


def _idoso_do_usuario(usuario: models.Usuario, db: Session) -> models.Idoso:
    idoso = db.query(models.Idoso).filter(models.Idoso.usuario_id == usuario.id).first()
    if not idoso:
        raise HTTPException(status_code=403, detail="Esta conta não é de um idoso.")
    return idoso


@router.get("/medicamentos")
def listar_medicamentos(
    usuario: models.Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    idoso = _idoso_do_usuario(usuario, db)
    medicamentos = (
        db.query(models.Medicamento)
        .filter(models.Medicamento.idoso_id == idoso.id, models.Medicamento.ativo == True)  # noqa: E712
        .all()
    )
    return [
        {
            "id": m.id,
            "nome": m.nome,
            "dose": m.dose,
            "horario": m.horario,
            "frequencia": m.frequencia,
        }
        for m in medicamentos
    ]


@router.get("/historico")
def historico_consultas(
    usuario: models.Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    idoso = _idoso_do_usuario(usuario, db)
    consultas = (
        db.query(models.Consulta)
        .filter(models.Consulta.idoso_id == idoso.id, models.Consulta.status == models.StatusConsulta.concluida)
        .order_by(models.Consulta.data.desc())
        .all()
    )
    return [
        {
            "id": c.id,
            "data": c.data.isoformat(),
            "horario": c.horario,
            "profissional_id": c.profissional_id,
            "anotacoes": c.anotacoes,
        }
        for c in consultas
    ]


@router.get("/documentos")
def listar_documentos(
    usuario: models.Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    idoso = _idoso_do_usuario(usuario, db)
    documentos = (
        db.query(models.Documento)
        .filter(models.Documento.idoso_id == idoso.id)
        .order_by(models.Documento.data_criacao.desc())
        .all()
    )
    return [
        {
            "id": d.id,
            "tipo": d.tipo,
            "arquivo_url": d.arquivo_url,
            "data_criacao": d.data_criacao.isoformat() if d.data_criacao else None,
        }
        for d in documentos
    ]


@router.get("/profissionais-disponiveis")
def profissionais_disponiveis(db: Session = Depends(get_db)):
    """Lista médicos disponíveis para agendamento (tela de escolha do médico)."""
    medicos = (
        db.query(models.Profissional)
        .filter(models.Profissional.tipo == models.Modalidade.medico)
        .all()
    )
    return [
        {
            "id": p.id,
            "nome": p.usuario.nome,
            "especialidade": p.especialidade,
        }
        for p in medicos
    ]
