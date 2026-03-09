from pydantic import BaseModel
from typing import List

class ProjetoCreateSchema(BaseModel):
    nome_projeto: str
    descricao: str

class ProjetoBuscaSchema(BaseModel):
    id: int

class ProjetoViewSchema(BaseModel):
    id: int
    nome_projeto: str
    descricao: str

class ProjetoListSchema(BaseModel):
    projetos: List[ProjetoViewSchema]

def apresenta_projeto(projeto) -> dict:
    return {
        "id": projeto.id,
        "nome_projeto": projeto.nome_projeto,
        "descricao": projeto.descricao
    }

def apresenta_projetos(projetos) -> dict:
    result = []

    for projeto in projetos:
        result.append(apresenta_projeto(projeto))
    
    return {
            "projetos": result,
            "total": len(result)
            }