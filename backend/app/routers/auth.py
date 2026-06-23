from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import models, schemas, security
from ..database import get_db

router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post("/cadastro", response_model=schemas.TokenResponse, status_code=status.HTTP_201_CREATED)
def cadastro(dados: schemas.CadastroRequest, db: Session = Depends(get_db)):
    if db.query(models.Usuario).filter(models.Usuario.email == dados.email).first():
        raise HTTPException(status_code=400, detail="Este e-mail já está cadastrado.")

    usuario = models.Usuario(
        nome=dados.nome,
        telefone=dados.telefone,
        email=dados.email,
        senha_hash=security.hash_senha(dados.senha),
        modalidade=dados.modalidade,
    )
    db.add(usuario)
    db.flush()  # gera usuario.id sem fechar a transação

    if dados.modalidade == models.Modalidade.idoso:
        idoso = models.Idoso(
            usuario_id=usuario.id,
            data_nascimento=dados.data_nascimento,
        )
        db.add(idoso)

    else:
        # médico, cuidador, personal ou nutricionista
        profissional = models.Profissional(
            usuario_id=usuario.id,
            tipo=dados.modalidade,
            registro_profissional=dados.registro_profissional,
            especialidade=dados.especialidade,
        )
        db.add(profissional)
        db.flush()

        if dados.modalidade == models.Modalidade.cuidador and dados.ids_idosos_vinculados:
            idosos = db.query(models.Idoso).filter(
                models.Idoso.id.in_(dados.ids_idosos_vinculados)
            ).all()
            profissional.idosos_vinculados.extend(idosos)

    db.commit()
    db.refresh(usuario)

    token = security.criar_access_token({"usuario_id": usuario.id, "modalidade": usuario.modalidade.value})
    return schemas.TokenResponse(
        access_token=token,
        modalidade=usuario.modalidade,
        nome=usuario.nome,
        usuario_id=usuario.id,
    )


@router.post("/login", response_model=schemas.TokenResponse)
def login(dados: schemas.LoginRequest, db: Session = Depends(get_db)):
    erro = HTTPException(status_code=401, detail="E-mail ou senha incorretos.")

    usuario = db.query(models.Usuario).filter(models.Usuario.email == dados.email).first()
    if not usuario or not security.verificar_senha(dados.senha, usuario.senha_hash):
        raise erro

    token = security.criar_access_token({"usuario_id": usuario.id, "modalidade": usuario.modalidade.value})
    return schemas.TokenResponse(
        access_token=token,
        modalidade=usuario.modalidade,
        nome=usuario.nome,
        usuario_id=usuario.id,
    )
