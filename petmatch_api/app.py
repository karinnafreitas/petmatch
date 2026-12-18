from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote

from sqlalchemy.exc import IntegrityError

from model import Session, Pet, Comentario, Adotante
from logger import logger
from schemas import *
from compatibilidade import ordenar_por_compatibilidade
from flask_cors import CORS

info = Info(title="PetMatch API", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
pet_tag = Tag(name="Pet", description="Adição, visualização e remoção de pets à base")
comentario_tag = Tag(name="Comentario", description="Adição de um comentário à um pet cadastrado na base")
adotante_tag = Tag(name="Adotante", description="Adição, visualização e remoção de adotantes à base")


@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação.
    """
    return redirect('/openapi')


@app.post('/pet', tags=[pet_tag],
          responses={"200": PetViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_pet(form: PetSchema):
    """Adiciona um novo Pet à base de dados

    Retorna uma representação dos pets e comentários associados.
    """
    pet = Pet(
        nome=form.nome,
        especie=form.especie,
        porte=form.porte,
        idadeMeses=form.idadeMeses,
        peso=form.peso,
        energia=form.energia,
        aceitaCriancas=form.aceitaCriancas,
        aceitaPets=form.aceitaPets)

    
    logger.debug(f"Adicionando pet de nome: '{pet.nome}'")
    try:
        # criando conexão com a base
        session = Session()
        # adicionando pet
        session.add(pet)
        # efetivando o camando de adição de novo item na tabela
        session.commit()
        logger.debug(f"Adicionado pet de nome: '{pet.nome}'")
        return apresenta_pet(pet), 200

    except IntegrityError as e:
        # como a duplicidade do nome é a provável razão do IntegrityError
        error_msg = "Pet de mesmo nome já salvo na base :/"
        logger.warning(f"Erro ao adicionar pet '{pet.nome}', {error_msg}")
        return {"mesage": error_msg}, 409

    except Exception as e:
        # caso um erro fora do previsto
        error_msg = "Não foi possível salvar novo pet :/"
        logger.warning(f"Erro ao adicionar pet '{pet.nome}', {error_msg}")
        return {"mesage": error_msg}, 400


@app.get('/pets', tags=[pet_tag],
         responses={"200": ListagemPetSchema, "404": ErrorSchema})
def get_pets():
    """Faz a busca por todos os Pets cadastrados

    Retorna uma representação da listagem de pets.
    """
    logger.debug(f"Coletando pets ")
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    pets = session.query(Pet).all()

    if not pets:
        # se não há pets cadastrados
        return {"pets": []}, 200
    else:
        logger.debug(f"%d pets econtrados" % len(pets))
        # retorna a representação de pet
        print(pets)
        return apresenta_pets(pets), 200


@app.get('/pet', tags=[pet_tag],
         responses={"200": PetViewSchema, "404": ErrorSchema})
def get_pet(query: PetBuscaSchema):
    """Faz a busca por um Pet a partir do id do pet

    Retorna uma representação dos pets e comentários associados.
    """
    pet_nome = query.nome
    logger.debug(f"Coletando dados sobre pet #{pet_nome}")
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    pet = session.query(Pet).filter(Pet.nome == pet_nome).first()

    if not pet:
        # se o pet não foi encontrado
        error_msg = "Pet não encontrado na base :/"
        logger.warning(f"Erro ao buscar pet '{pet_nome}', {error_msg}")
        return {"mesage": error_msg}, 404
    else:
        logger.debug(f"Pet econtrado: '{pet.nome}'")
        # retorna a representação de pet
        return apresenta_pet(pet), 200


@app.delete('/pet', tags=[pet_tag],
            responses={"200": PetDelSchema, "404": ErrorSchema})
def del_pet(query: PetBuscaSchema):
    """Deleta um Pet a partir do nome de pet informado

    Retorna uma mensagem de confirmação da remoção.
    """
    pet_nome = unquote(unquote(query.nome))
    print(pet_nome)
    logger.debug(f"Deletando dados sobre pet #{pet_nome}")
    # criando conexão com a base
    session = Session()
    # fazendo a remoção
    count = session.query(Pet).filter(Pet.nome == pet_nome).delete()
    session.commit()

    if count:
        # retorna a representação da mensagem de confirmação
        logger.debug(f"Deletado pet #{pet_nome}")
        return {"mesage": "Pet removido", "id": pet_nome}
    else:
        # se o pet não foi encontrado
        error_msg = "Pet não encontrado na base :/"
        logger.warning(f"Erro ao deletar pet #'{pet_nome}', {error_msg}")
        return {"mesage": error_msg}, 404


@app.post('/cometario', tags=[comentario_tag],
          responses={"200": PetViewSchema, "404": ErrorSchema})
def add_comentario(form: ComentarioSchema):
    """Adiciona de um novo comentário à um pet cadastrado na base identificado pelo id

    Retorna uma representação dos pets e comentários associados.
    """
    pet_id  = form.pet_id
    logger.debug(f"Adicionando comentários ao pet #{pet_id}")
    # criando conexão com a base
    session = Session()
    # fazendo a busca pelo pet
    pet = session.query(Pet).filter(Pet.id == pet_id).first()

    if not pet:
        # se pet não encontrado
        error_msg = "Pet não encontrado na base :/"
        logger.warning(f"Erro ao adicionar comentário ao pet '{pet_id}', {error_msg}")
        return {"mesage": error_msg}, 404

    # criando o comentário
    texto = form.texto
    comentario = Comentario(texto)

    # adicionando o comentário ao pet
    pet.adiciona_comentario(comentario)
    session.commit()

    logger.debug(f"Adicionado comentário ao pet #{pet_id}")

    # retorna a representação de pet
    return apresenta_pet(pet), 200


@app.post('/adotante', tags=[adotante_tag],
          responses={"200": AdotanteViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_adotante(form: AdotanteSchema):
    """Adiciona um novo Adotante à base de dados

    Retorna uma representação do adotante cadastrado.
    """
    adotante = Adotante(
        nome=form.nome,
        email=form.email,
        moradia=form.moradia,
        nivelAtividade=form.nivelAtividade,
        temCriancas=form.temCriancas,
        temPets=form.temPets)

    logger.debug(f"Adicionando adotante de email: '{adotante.email}'")
    try:
        session = Session()
        session.add(adotante)
        session.commit()
        logger.debug(f"Adicionado adotante de email: '{adotante.email}'")
        return apresenta_adotante(adotante), 200

    except IntegrityError as e:
        error_msg = "Adotante de mesmo email já salvo na base :/"
        logger.warning(f"Erro ao adicionar adotante '{adotante.email}', {error_msg}")
        return {"mesage": error_msg}, 409

    except Exception as e:
        error_msg = "Não foi possível salvar novo adotante :/"
        logger.warning(f"Erro ao adicionar adotante '{adotante.email}', {error_msg}")
        return {"mesage": error_msg}, 400


@app.get('/adotantes', tags=[adotante_tag],
         responses={"200": ListagemAdotanteSchema, "404": ErrorSchema})
def get_adotantes():
    """Faz a busca por todos os Adotantes cadastrados

    Retorna uma representação da listagem de adotantes.
    """
    logger.debug(f"Coletando adotantes ")
    session = Session()
    adotantes = session.query(Adotante).all()

    if not adotantes:
        return {"adotantes": []}, 200
    else:
        logger.debug(f"%d adotantes econtrados" % len(adotantes))
        return apresenta_adotantes(adotantes), 200


@app.get('/adotante', tags=[adotante_tag],
         responses={"200": AdotanteViewSchema, "404": ErrorSchema})
def get_adotante(query: AdotanteBuscaSchema):
    """Faz a busca por um Adotante a partir do email

    Retorna uma representação do adotante.
    """
    adotante_email = query.email
    logger.debug(f"Coletando dados sobre adotante #{adotante_email}")
    session = Session()
    adotante = session.query(Adotante).filter(Adotante.email == adotante_email).first()

    if not adotante:
        error_msg = "Adotante não encontrado na base :/"
        logger.warning(f"Erro ao buscar adotante '{adotante_email}', {error_msg}")
        return {"mesage": error_msg}, 404
    else:
        logger.debug(f"Adotante econtrado: '{adotante.email}'")
        return apresenta_adotante(adotante), 200


@app.delete('/adotante', tags=[adotante_tag],
            responses={"200": AdotanteDelSchema, "404": ErrorSchema})
def del_adotante(query: AdotanteBuscaSchema):
    """Deleta um Adotante a partir do email informado

    Retorna uma mensagem de confirmação da remoção.
    """
    adotante_email = unquote(unquote(query.email))
    logger.debug(f"Deletando dados sobre adotante #{adotante_email}")
    session = Session()
    count = session.query(Adotante).filter(Adotante.email == adotante_email).delete()
    session.commit()

    if count:
        logger.debug(f"Deletado adotante #{adotante_email}")
        return {"mesage": "Adotante removido", "email": adotante_email}
    else:
        error_msg = "Adotante não encontrado na base :/"
        logger.warning(f"Erro ao deletar adotante #'{adotante_email}', {error_msg}")
        return {"mesage": error_msg}, 404


@app.get('/compatibilidade', tags=[adotante_tag],
         responses={"200": ListagemCompatibilidadeSchema, "404": ErrorSchema})
def get_compatibilidade(query: AdotanteBuscaSchema):
    """Avalia a compatibilidade de um adotante com os pets cadastrados

    Retorna os pets em ordem decrescente de compatibilidade.
    """
    adotante_email = query.email
    logger.debug(f"Calculando compatibilidade do adotante #{adotante_email}")
    session = Session()
    adotante = session.query(Adotante).filter(Adotante.email == adotante_email).first()

    if not adotante:
        error_msg = "Adotante não encontrado na base :/"
        logger.warning(f"Erro ao calcular compatibilidade de '{adotante_email}', {error_msg}")
        return {"mesage": error_msg}, 404

    pets = session.query(Pet).all()
    avaliados = ordenar_por_compatibilidade(pets, adotante)
    logger.debug(f"%d pets avaliados para '{adotante.email}'" % len(avaliados))
    return apresenta_compatibilidade(adotante, avaliados), 200
