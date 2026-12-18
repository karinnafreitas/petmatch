from sqlalchemy import Boolean, Column, String, Integer, DateTime
from datetime import datetime
from typing import Union

from  model import Base


class Adotante(Base):
    __tablename__ = 'adotante'

    id = Column("pk_adotante", Integer, primary_key=True)
    nome = Column(String(140))
    email = Column(String(140), unique=True)
    moradia = Column(String(140))
    nivelAtividade = Column(String(140))
    temCriancas = Column(Boolean)
    temPets = Column(Boolean)
    data_insercao = Column(DateTime, default=datetime.now())

    def __init__(self, nome:str, email:str, moradia:str, nivelAtividade:str, temCriancas:bool, temPets:bool,
                 data_insercao:Union[DateTime, None] = None):
        """
        Cria um Adotante

        Arguments:
            nome: nome do adotante.
            email: email do adotante.
            moradia: moradia do adotante.
            nivelAtividade: nível de atividade do adotante.
            temCriancas: se o adotante tem crianças.
            temPets: se o adotante tem outros pets.
            data_insercao: data de quando o adotante foi inserido à base
        """
        self.nome = nome
        self.email = email
        self.moradia = moradia
        self.nivelAtividade = nivelAtividade
        self.temCriancas = temCriancas
        self.temPets = temPets

        # se não for informada, será a data exata da inserção no banco
        if not data_insercao:
            self.data_insercao = datetime.now()
        # se não for informada, será a data exata da inserção no banco
        if data_insercao:
            self.data_insercao = data_insercao

