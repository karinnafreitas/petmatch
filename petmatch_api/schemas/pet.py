from pydantic import BaseModel
from typing import Optional, List
from model.pet import Pet

from schemas import ComentarioSchema


class PetSchema(BaseModel):
    """ Define como um novo pet a ser inserido deve ser representado
    """
    nome: str = "Luna"
    especie: str = "Cachorro"
    porte: str = "Pequeno"
    idadeMeses: int = 24
    peso: float = 4.5
    energia: str = "Alto"
    aceitaCriancas: bool = True
    aceitaPets: bool = True


class PetBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita apenas com base no nome do pet.
    """
    nome: str = "Teste"


class ListagemPetSchema(BaseModel):
    """ Define como uma listagem de pets será retornada.
    """
    pets:List[PetSchema]


def apresenta_pets(pets: List[Pet]):
    """ Retorna uma representação do pet seguindo o schema definido em
        PetViewSchema.
    """
    result = []
    for pet in pets:
        result.append({
            "nome": pet.nome,
            "especie": pet.especie,
            "porte": pet.porte,
            "idadeMeses": pet.idadeMeses,
            "peso": pet.peso,
            "energia": pet.energia,
            "aceitaCriancas": pet.aceitaCriancas,
            "aceitaPets": pet.aceitaPets
        })

    return {"pets": result}


class PetViewSchema(BaseModel):
    """ Define como um pet será retornado: pet + comentários.
    """
    id: int = 1
    nome: str = "Luna"
    especie: str = "Cachorro"
    porte: str = "Pequeno"
    idadeMeses: int = 24
    peso: float = 4.5
    energia: str = "Alto"
    aceitaCriancas: bool = True
    aceitaPets: bool = True
    total_cometarios: int = 1
    comentarios:List[ComentarioSchema]


class PetDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição
        de remoção.
    """
    mesage: str
    nome: str

def apresenta_pet(pet: Pet):
    """ Retorna uma representação do pet seguindo o schema definido em
        PetViewSchema.
    """
    return {
        "id": pet.id,
        "nome": pet.nome,
        "especie": pet.especie,
        "porte": pet.porte,
        "idadeMeses": pet.idadeMeses,
        "peso": pet.peso,
        "energia": pet.energia,
        "aceitaCriancas": pet.aceitaCriancas,
        "aceitaPets": pet.aceitaPets,
        "total_cometarios": len(pet.comentarios),
        "comentarios": [{"texto": c.texto} for c in pet.comentarios]
    }
