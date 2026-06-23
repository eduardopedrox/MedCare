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
