from pydantic import BaseModel
from typing import List


class PetCompatibilidadeSchema(BaseModel):
    """ Define como um pet avaliado será retornado.
    """
    nome: str = "Luna"
    especie: str = "cachorro"
    porte: str = "pequeno"
    energia: str = "alta"
    compatibilidade: int = 100


class ListagemCompatibilidadeSchema(BaseModel):
    """ Define a listagem de pets ordenada por compatibilidade.
    """
    adotante: str = "Maria Louca dos Gatos"
    pets: List[PetCompatibilidadeSchema]


def apresenta_compatibilidade(adotante, avaliados):
    """ Retorna a listagem de pets já ordenada pela nota de compatibilidade.
    """
    return {
        "adotante": adotante.nome,
        "pets": [
            {
                "nome": pet.nome,
                "especie": pet.especie,
                "porte": pet.porte,
                "energia": pet.energia,
                "compatibilidade": pontos,
            }
            for pontos, pet in avaliados
        ],
    }
