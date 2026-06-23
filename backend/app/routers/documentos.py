from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import shutil
import os
import uuid
from ..database import get_db
from ..models import Documento

router = APIRouter(prefix="/documentos", tags=["Documentos"])

UPLOAD_DIR = "uploads/pdfs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload/{idoso_id}")
async def upload_documento(idoso_id: str, tipo: str, file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Apenas arquivos PDF são permitidos.")
    
    file_id = str(uuid.uuid4())
    file_path = f"{UPLOAD_DIR}/{file_id}_{file.filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    novo_doc = Documento(
        id=file_id,
        idoso_id=idoso_id,
        tipo=tipo, # receita, diagnostico, plano_alimentar, plano_exercicios
        arquivo_url=file_path
    )
    db.add(novo_doc)
    db.commit()
    db.refresh(novo_doc)
    return {"mensagem": "Documento salvo com sucesso!", "url": file_path}

@router.get("/download/{doc_id}")
async def baixar_documento(doc_id: str, db: Session = Depends(get_db)):
    doc = db.query(Documento).filter(Documento.id == doc_id).first()
    if not doc or not os.path.exists(doc.arquivo_url):
        raise HTTPException(status_code=404, detail="Documento não encontrado")
    return FileResponse(path=doc.arquivo_url, filename=f"{doc.tipo}.pdf", media_type='application/pdf')