from sqlalchemy import Column, Integer, String
from database.database import Base

class Projeto(Base):
    __tablename__ = "projeto"

    id = Column(Integer, primary_key=True)
    nome_projeto = Column(String(100), unique=True)
    descricao = Column(String(300), nullable=False)