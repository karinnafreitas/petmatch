from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from datetime import datetime
from typing import Union

from  model import Base


class Comentario(Base):
    __tablename__ = 'comentario'

    id = Column(Integer, primary_key=True)
    texto = Column(String(4000))
    data_insercao = Column(DateTime, default=datetime.now())

    # Definição do relacionamento entre o comentário e um pet.
    pet = Column(Integer, ForeignKey("pet.pk_pet"), nullable=False)

    def __init__(self, texto:str, pet:int, data_insercao:Union[DateTime, None] = None):
        """
        Cria um Comentário

        Arguments:
            texto: o texto de um comentário.
            pet: o id do pet ao qual o comentário se refere.
            data_insercao: data de quando o comentário foi feito ou inserido
                           à base
        """
        self.texto = texto
        self.pet = pet
        if data_insercao:
            self.data_insercao = data_insercao

    # Devo definir um relacionamento entre o comentario e um adotante??
