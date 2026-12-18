from sqlalchemy import Column, String, Integer, DateTime, Float, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from  model import Base, Comentario


class Pet(Base):
    __tablename__ = 'pet'

    id = Column("pk_pet", Integer, primary_key=True)
    nome = Column(String(140), unique=True)
    especie = Column(String(140))
    porte = Column(String(140))
    idadeMeses = Column(Integer)
    peso = Column(Float)
    energia = Column(String(140))
    aceitaCriancas = Column(Boolean)
    aceitaPets = Column(Boolean)
    data_insercao = Column(DateTime, default=datetime.now())

    # Definição do relacionamento entre o pet e o comentário.
    # Essa relação é implicita, não está salva na tabela 'pet',
    # mas aqui estou deixando para SQLAlchemy a responsabilidade
    # de reconstruir esse relacionamento.
    comentarios = relationship("Comentario")

    def __init__(self, nome:str, especie:str, porte:str, idadeMeses:int, peso:float,
                 energia:str, aceitaCriancas:bool, aceitaPets:bool,
                 data_insercao:Union[DateTime, None] = None):
        """
        Cria um Pet

        Arguments:
            nome: nome do pet.
            especie: espécie do pet.
            porte: porte do pet.
            idadeMeses: idade do pet em meses.
            peso: peso do pet.
            energia: nível de energia do pet.
            aceitaCriancas: se o pet aceita crianças.
            aceitaPets: se o pet aceita outros pets.
            data_insercao: data de quando o pet foi inserido à base
        """
        self.nome = nome
        self.especie = especie
        self.porte = porte
        self.idadeMeses = idadeMeses
        self.peso = peso
        self.energia = energia
        self.aceitaCriancas = aceitaCriancas
        self.aceitaPets = aceitaPets
        # se não for informada, será o data exata da inserção no banco
        if not data_insercao:
            self.data_insercao = datetime.now()
        # se não for informada, será o data exata da inserção no banco
        if data_insercao:
            self.data_insercao = data_insercao

    def adiciona_comentario(self, comentario:Comentario):
        """ Adiciona um novo comentário ao Pet
        """
        self.comentarios.append(comentario)

