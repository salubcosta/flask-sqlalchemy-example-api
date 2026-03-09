from flask_openapi3 import APIBlueprint, Tag
# from flask import Blueprint

from schemas.projeto_schema import (
    ProjetoCreateSchema,
    ProjetoBuscaSchema
)

from services.projeto_service import (
    criar_novo_projeto,
    obter_projetos,
    obter_projeto,
    remover_projeto
)

"""
Responsável pelos endpoints
"""

projeto_tag = Tag(name="Projetos")
bp_projetos = APIBlueprint("projetos", __name__)

@bp_projetos.post("/projeto", tags=[projeto_tag])
def add_projeto(form: ProjetoCreateSchema):
    return criar_novo_projeto(
        form.nome_projeto,
        form.descricao
    )

@bp_projetos.get("/projetos", tags=[projeto_tag])
def get_projetos():
    return obter_projetos()

@bp_projetos.get("/projeto", tags=[projeto_tag])
def get_projeto(query: ProjetoBuscaSchema):
    return obter_projeto(query.id)

@bp_projetos.delete("/projeto", tags=[projeto_tag])
def delete_projeto(query: ProjetoBuscaSchema):
    return remover_projeto(query.id)