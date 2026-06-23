from sqlalchemy import Column, String, ForeignKey, DateTime, Enum, Boolean, Table
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from .database import Base

class ModalidadeEnum(str, enum.Enum):
    idoso = "idoso"
    medico = "medico"
    cuidador = "cuidador"
    personal = "personal"
    nutricionista = "nutricionista"

# Alias para compatibilidade com importações existentes em schemas e routers
Modalidade = ModalidadeEnum

class StatusConsulta(str, enum.Enum):
    agendada = "agendada"
    concluida = "concluida"
    cancelada = "cancelada"

# Tabela associativa Muitos-para-Muitos entre Cuidador e Idoso
cuidador_idoso_association = Table(
    'cuidador_idoso', Base.metadata,
    Column('cuidador_id', String, ForeignKey('usuarios.id')),
    Column('idoso_id', String, ForeignKey('idosos.id'))
)

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(String, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    senha_hash = Column(String, nullable=False)
    telefone = Column(String)
    modalidade = Column(Enum(ModalidadeEnum), nullable=False)
    
    idoso_perfil = relationship("Idoso", back_populates="usuario", uselist=False)
    profissional_perfil = relationship("Profissional", back_populates="usuario", uselist=False)

class Idoso(Base):
    __tablename__ = "idosos"
    id = Column(String, primary_key=True, index=True)
    usuario_id = Column(String, ForeignKey("usuarios.id"))
    data_nascimento = Column(DateTime)
    observacoes_gerais = Column(String)

    usuario = relationship("Usuario", back_populates="idoso_perfil")
    cuidadores = relationship("Usuario", secondary=cuidador_idoso_association)
    consultas = relationship("Consulta", back_populates="idoso")
    medicamentos = relationship("Medicamento", back_populates="idoso")
    documentos = relationship("Documento", back_populates="idoso")

class Profissional(Base):
    __tablename__ = "profissionais"
    id = Column(String, primary_key=True, index=True)
    usuario_id = Column(String, ForeignKey("usuarios.id"))
    registro_profissional = Column(String) # CRM, CRN, CREF
    
    usuario = relationship("Usuario", back_populates="profissional_perfil")
    consultas = relationship("Consulta", back_populates="profissional")

class Consulta(Base):
    __tablename__ = "consultas"
    id = Column(String, primary_key=True, index=True)
    idoso_id = Column(String, ForeignKey("idosos.id"))
    profissional_id = Column(String, ForeignKey("profissionais.id"))
    data_horario = Column(DateTime, nullable=False)
    status = Column(Enum(StatusConsulta), default=StatusConsulta.agendada)
    anotacoes = Column(String)

    idoso = relationship("Idoso", back_populates="consultas")
    profissional = relationship("Profissional", back_populates="consultas")

class Medicamento(Base):
    __tablename__ = "medicamentos"
    id = Column(String, primary_key=True, index=True)
    idoso_id = Column(String, ForeignKey("idosos.id"))
    nome = Column(String, nullable=False)
    dose = Column(String)
    horario = Column(String)
    frequencia = Column(String)
    ativo = Column(Boolean, default=True)

    idoso = relationship("Idoso", back_populates="medicamentos")

class Documento(Base):
    __tablename__ = "documentos"
    id = Column(String, primary_key=True, index=True)
    idoso_id = Column(String, ForeignKey("idosos.id"))
    tipo = Column(String) # 'receita', 'diagnostico', 'plano_alimentar', 'plano_exercicios'
    arquivo_url = Column(String, nullable=False)
    data_criacao = Column(DateTime, default=datetime.utcnow)

    idoso = relationship("Idoso", back_populates="documentos")