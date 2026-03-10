from database.database import Session
from models.projeto import Projeto
from sqlalchemy.exc import IntegrityError

"""
Responsável por acessar banco de dados
"""

def criar_projeto(nome_projeto: str, descricao: str) -> Projeto:
    with Session() as session:
        projeto = Projeto(
            nome_projeto=nome_projeto,
            descricao = descricao
        )
        try:
            session.add(projeto)
            session.commit()
            session.refresh(projeto) # Isso evita erro de detachedInstanceError
            return projeto
        except IntegrityError:
            session.rollback()
            return None

def listar_projetos():
    with Session() as session:
        return session.query(Projeto).all()

def buscar_projeto_por_id(id: int):
    with Session() as session:
        return session.query(Projeto).filter(Projeto.id == id).first()

def deletar_projeto(id: int):
    with Session() as session:
        count = session.query(Projeto).filter(Projeto.id == id).delete()
        session.commit()
        return count