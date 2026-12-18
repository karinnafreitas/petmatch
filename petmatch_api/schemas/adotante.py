from pydantic import BaseModel
from typing import List
from model.adotante import Adotante


class AdotanteSchema(BaseModel):
    """ Define como um novo adotante a ser inserido deve ser representado
    """
    nome: str = "Maria Louca dos Gatos"
    email: str = "Maria_adotante@example.com"
    moradia: str = "apartamento"
    nivelAtividade: str = "media"
    temCriancas: bool = True
    temPets: bool = True


class AdotanteBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita com base no email do adotante.
    """
    email: str = "Maria_adotante@example.com"


class AdotanteViewSchema(BaseModel):
    """ Define como um adotante será retornado.
    """
    id: int = 1
    nome: str = "Maria Louca dos Gatos"
    email: str = "Maria_adotante@example.com"
    moradia: str = "apartamento"
    nivelAtividade: str = "media"
    temCriancas: bool = True
    temPets: bool = True


class ListagemAdotanteSchema(BaseModel):
    """ Define como uma listagem de adotantes será retornada.
    """
    adotantes: List[AdotanteViewSchema]


class AdotanteDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição
        de remoção.
    """
    mesage: str
    email: str


def apresenta_adotante(adotante: Adotante):
    """ Retorna uma representação do adotante seguindo o schema definido em
        AdotanteViewSchema.
    """
    return {
        "id": adotante.id,
        "nome": adotante.nome,
        "email": adotante.email,
        "moradia": adotante.moradia,
        "nivelAtividade": adotante.nivelAtividade,
        "temCriancas": adotante.temCriancas,
        "temPets": adotante.temPets,
    }


def apresenta_adotantes(adotantes: List[Adotante]):
    """ Retorna uma representação da listagem de adotantes.
    """
    return {"adotantes": [apresenta_adotante(adotante) for adotante in adotantes]}
