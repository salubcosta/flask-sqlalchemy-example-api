from database.database import Session
from models.projeto import Projeto

"""
Responsável por acessar banco de dados
"""

def criar_projeto(nome_projeto: str, descricao: str) -> Projeto:
    session = Session()

    projeto = Projeto(
        nome_projeto=nome_projeto,
        descricao = descricao
    )

    session.add(projeto)
    session.commit()
    session.refresh(projeto) # Isso evita erro de detachedInstanceError
    return projeto

def listar_projetos():
    session = Session()
    return session.query(Projeto).all()

def buscar_projeto_por_id(id: int):
    session = Session()
    return session.query(Projeto).filter(Projeto.id == id).first()

def deletar_projeto(id: int):
    session = Session()

    count = session.query(Projeto).filter(Projeto.id == id).delete()

    session.commit()

    return count