"""
Modelo de dados — implementa as entidades da Seção 7 do spec MedCare Senes.
"""
import enum
import datetime as dt

from sqlalchemy import (
    Column, Integer, String, Boolean, ForeignKey, DateTime, Date, Text, Enum, Table
)
from sqlalchemy.orm import relationship

from .database import Base


class Modalidade(str, enum.Enum):
    idoso = "idoso"
    medico = "medico"
    cuidador = "cuidador"
    personal = "personal"
    nutricionista = "nutricionista"


class StatusConsulta(str, enum.Enum):
    agendada = "agendada"
    concluida = "concluida"
    cancelada = "cancelada"


class TipoDocumento(str, enum.Enum):
    receita = "receita"
    diagnostico = "diagnostico"
    plano_alimentar = "plano_alimentar"
    plano_exercicios = "plano_exercicios"


# Tabela de associação muitos-para-muitos: Cuidador <-> Idoso
cuidador_idoso = Table(
    "cuidador_idoso",
    Base.metadata,
    Column("cuidador_id", Integer, ForeignKey("profissionais.id"), primary_key=True),
    Column("idoso_id", Integer, ForeignKey("idosos.id"), primary_key=True),
)


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    senha_hash = Column(String(255), nullable=False)
    telefone = Column(String(30), nullable=False)
    modalidade = Column(Enum(Modalidade), nullable=False)
    criado_em = Column(DateTime, default=dt.datetime.utcnow)

    idoso = relationship("Idoso", back_populates="usuario", uselist=False)
    profissional = relationship("Profissional", back_populates="usuario", uselist=False)


class Idoso(Base):
    __tablename__ = "idosos"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), unique=True, nullable=False)
    data_nascimento = Column(Date, nullable=True)
    observacoes_gerais = Column(Text, nullable=True)

    usuario = relationship("Usuario", back_populates="idoso")
    cuidadores = relationship("Profissional", secondary=cuidador_idoso, back_populates="idosos_vinculados")
    consultas = relationship("Consulta", back_populates="idoso")
    medicamentos = relationship("Medicamento", back_populates="idoso")
    documentos = relationship("Documento", back_populates="idoso")


class Profissional(Base):
    """Cobre médico, cuidador, personal e nutricionista — diferenciados por `tipo`."""
    __tablename__ = "profissionais"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), unique=True, nullable=False)
    tipo = Column(Enum(Modalidade), nullable=False)  # medico | cuidador | personal | nutricionista
    registro_profissional = Column(String(50), nullable=True)  # CRM, CRN, CREF etc.
    especialidade = Column(String(100), nullable=True)

    usuario = relationship("Usuario", back_populates="profissional")
    idosos_vinculados = relationship("Idoso", secondary=cuidador_idoso, back_populates="cuidadores")
    consultas = relationship("Consulta", back_populates="profissional")


class Consulta(Base):
    __tablename__ = "consultas"

    id = Column(Integer, primary_key=True, index=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    profissional_id = Column(Integer, ForeignKey("profissionais.id"), nullable=False)
    data = Column(Date, nullable=False)
    horario = Column(String(10), nullable=False)  # ex: "14:30"
    status = Column(Enum(StatusConsulta), default=StatusConsulta.agendada)
    anotacoes = Column(Text, nullable=True)

    idoso = relationship("Idoso", back_populates="consultas")
    profissional = relationship("Profissional", back_populates="consultas")
    diagnosticos = relationship("Diagnostico", back_populates="consulta")


class Diagnostico(Base):
    __tablename__ = "diagnosticos"

    id = Column(Integer, primary_key=True, index=True)
    consulta_id = Column(Integer, ForeignKey("consultas.id"), nullable=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    profissional_id = Column(Integer, ForeignKey("profissionais.id"), nullable=False)
    descricao = Column(Text, nullable=False)
    data = Column(DateTime, default=dt.datetime.utcnow)

    consulta = relationship("Consulta", back_populates="diagnosticos")


class Medicamento(Base):
    __tablename__ = "medicamentos"

    id = Column(Integer, primary_key=True, index=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    nome = Column(String(150), nullable=False)
    dose = Column(String(50), nullable=False)
    horario = Column(String(10), nullable=False)
    frequencia = Column(String(50), nullable=False)  # ex: "diário", "12 em 12h"
    ativo = Column(Boolean, default=True)

    idoso = relationship("Idoso", back_populates="medicamentos")


class PlanoAlimentar(Base):
    __tablename__ = "planos_alimentares"

    id = Column(Integer, primary_key=True, index=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    nutricionista_id = Column(Integer, ForeignKey("profissionais.id"), nullable=False)
    conteudo = Column(Text, nullable=True)
    arquivo_pdf_url = Column(String(255), nullable=True)
    data_criacao = Column(DateTime, default=dt.datetime.utcnow)


class PlanoExercicios(Base):
    __tablename__ = "planos_exercicios"

    id = Column(Integer, primary_key=True, index=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    personal_id = Column(Integer, ForeignKey("profissionais.id"), nullable=False)
    conteudo = Column(Text, nullable=True)
    arquivo_pdf_url = Column(String(255), nullable=True)
    data_criacao = Column(DateTime, default=dt.datetime.utcnow)


class Desempenho(Base):
    __tablename__ = "desempenhos"

    id = Column(Integer, primary_key=True, index=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    personal_id = Column(Integer, ForeignKey("profissionais.id"), nullable=False)
    descricao = Column(Text, nullable=False)
    data = Column(DateTime, default=dt.datetime.utcnow)


class Receita(Base):
    __tablename__ = "receitas"

    id = Column(Integer, primary_key=True, index=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    medico_id = Column(Integer, ForeignKey("profissionais.id"), nullable=False)
    arquivo_pdf_url = Column(String(255), nullable=False)
    data = Column(DateTime, default=dt.datetime.utcnow)


class Mensagem(Base):
    __tablename__ = "mensagens"

    id = Column(Integer, primary_key=True, index=True)
    remetente_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    destinatario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)
    conteudo = Column(Text, nullable=False)
    data = Column(DateTime, default=dt.datetime.utcnow)
    lida = Column(Boolean, default=False)


class Documento(Base):
    __tablename__ = "documentos"

    id = Column(Integer, primary_key=True, index=True)
    idoso_id = Column(Integer, ForeignKey("idosos.id"), nullable=False)
    tipo = Column(Enum(TipoDocumento), nullable=False)
    arquivo_url = Column(String(255), nullable=False)
    data = Column(DateTime, default=dt.datetime.utcnow)

    idoso = relationship("Idoso", back_populates="documentos")
