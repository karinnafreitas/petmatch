# PetMatch API

API do MVP **PetMatch**, uma aplicação para aproximar pessoas interessadas em adoção dos pets disponíveis.

## Descrição do projeto

A API guarda dois tipos de cadastro:

- **Pets** disponíveis para adoção, com espécie, porte, idade, peso e energia.
- **Adotantes**, com moradia, nível de atividade e indicação de crianças ou outros pets em casa.

A partir do email de um adotante, a rota de compatibilidade devolve os pets **do mais compatível para o menos compatível**. A nota vai de **0 a 100** e está em `compatibilidade.py`:

- **40 pontos** se o pet aceita crianças, ou se o adotante não tem crianças.
- **30 pontos** se o pet aceita outros pets, ou se o adotante não tem pets.
- **30 pontos** se a energia do pet é igual ao nível de atividade do adotante, **15** se a diferença é de um nível e **0** se a diferença é de dois.

Os níveis usados na comparação são `Baixo`, `Medio` e `Alto`.

Os dados ficam em um banco **SQLite**, no arquivo `database/db.sqlite3`.

## Instalação

É preciso ter o **Python** instalado. Os comandos devem ser executados na pasta `petmatch_api`.

1. Entre na pasta da API:

   ```
   cd petmatch_api
   ```

2. Crie e ative um ambiente virtual. No Windows:

   ```
   python -m venv ..\venv-api
   ..\venv-api\Scripts\activate
   ```

   Se a pasta `venv-api` já existir na raiz do projeto, basta ativá-la:

   ```
   ..\venv-api\Scripts\activate
   ```

3. Instale as bibliotecas listadas em `requirements.txt`:

   ```
   pip install -r requirements.txt
   ```

## Como executar

1. Ainda na pasta `petmatch_api`, com o ambiente virtual ativo, informe o arquivo da aplicação:

   ```
   $env:FLASK_APP = "app.py"
   ```

2. Inicie o servidor:

   ```
   flask run --host 0.0.0.0 --port 5000 --reload
   ```

   A opção `--reload` reinicia a API quando o código é alterado.

3. Abra [http://127.0.0.1:5000/openapi](http://127.0.0.1:5000/openapi) para consultar e testar as rotas.

## Rotas

### Pet

| Método | Rota | Função |
|---|---|---|
| `POST` | `/pet` | Cadastra um pet. O **nome** não pode se repetir. |
| `GET` | `/pets` | Lista todos os pets. |
| `GET` | `/pet?nome=` | Busca um pet pelo nome. |
| `DELETE` | `/pet?nome=` | Remove um pet pelo nome. |

Campos do cadastro: `nome`, `especie`, `porte`, `idadeMeses`, `peso`, `energia`, `aceitaCriancas` e `aceitaPets`.

### Adotante

| Método | Rota | Função |
|---|---|---|
| `POST` | `/adotante` | Cadastra um adotante. O **email** não pode se repetir. |
| `GET` | `/adotantes` | Lista todos os adotantes. |
| `GET` | `/adotante?email=` | Busca um adotante pelo email. |
| `DELETE` | `/adotante?email=` | Remove um adotante pelo email. |
| `GET` | `/compatibilidade?email=` | Ordena os pets pela compatibilidade com o adotante. |

Campos do perfil: `nome`, `email`, `moradia`, `nivelAtividade`, `temCriancas` e `temPets`.

### Comentário

| Método | Rota | Função |
|---|---|---|
| `POST` | `/cometario` | Adiciona um comentário a um pet, com `pet_id` e `texto`. |
