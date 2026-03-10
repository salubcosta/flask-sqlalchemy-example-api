from repositories.projeto_repository import (
    criar_projeto,
    listar_projetos,
    buscar_projeto_por_id,
    deletar_projeto
)

from schemas.projeto_schema import (
    apresenta_projeto,
    apresenta_projetos
)

from logger import logger


"""
Responsável pelas regras de negócio
"""

def criar_novo_projeto(nome_projeto: str, descricao: str):
    logger.debug(f"Criando projeto {nome_projeto}")

    projeto = criar_projeto(nome_projeto=nome_projeto, descricao=descricao)

    if not projeto:
        return {"message": "Projeto já existe"},409
    
    return apresenta_projeto(projeto=projeto)

def obter_projetos():
    logger.debug("Listando projetos")

    projetos = listar_projetos()

    if len(projetos) > 0:
        return apresenta_projetos(projetos=projetos)
    return {"message": "Nenhum projeto encontrado na base"}, 404


def obter_projeto(id: int):
    projeto = buscar_projeto_por_id(id)

    if not projeto:
        return {"message": "Projeto não encontrado"}, 404
    
    return apresenta_projeto(projeto=projeto)

def remover_projeto(id: int):
    count = deletar_projeto(id)

    if count == 0:
        return {"message": "Projeto não encontrado"}, 404

    return {"message": "Projeto removido"}