# PetMatch Front

Interface do MVP **PetMatch**. É uma página em HTML, CSS e JavaScript que conversa com a API em `http://127.0.0.1:5000`.

## Descrição do projeto

A página ajuda uma pessoa a ver os pets disponíveis, informar o próprio perfil e receber uma lista de pets ordenada pela compatibilidade.

A tela é dividida em três colunas:

- **Pets Cadastrados**, à esquerda. Carrega a lista ao abrir a página, pela rota `GET /pets`.
- **Meu Perfil**, no centro. Formulário com nome, email, tipo de moradia, nível de atividade, crianças e outros pets.
- **Pets mais Compatíveis**, à direita. Mostra o resultado depois que um perfil é criado ou encontrado.

Em telas estreitas, as colunas aparecem uma abaixo da outra, nessa mesma ordem.

O cálculo da nota fica na API. Os detalhes estão em `petmatch_api/README.md`.

## Instalação

Não há dependências para instalar no frontend. É preciso ter:

- um navegador atualizado;
- a **PetMatch API** em execução na porta `5000`.

Para instalar e iniciar a API, siga o `README.md` da pasta `petmatch_api`.

## Como executar

1. Confirme que a API responde em [http://127.0.0.1:5000/openapi](http://127.0.0.1:5000/openapi).
2. Abra o arquivo `index.html` no navegador.

## Como usar

### Criar perfil

1. Preencha todos os campos de **Meu Perfil**.
2. Em **Tem Crianças** e **Tem Pets**, escreva `sim` ou `não`.
3. Em **Nível de Atividade**, use `Baixo`, `Medio` ou `Alto`.
4. Clique em **Criar Perfil**.

O cadastro é enviado para `POST /adotante`. Se o email já existir, a página avisa e não cria outro perfil. Quando o cadastro funciona, a coluna da direita mostra os pets em ordem decrescente de compatibilidade.

### Buscar perfil

1. Informe o **email** de um adotante já cadastrado.
2. Clique em **Buscar Perfil**.

A página consulta `GET /adotante?email=`. Se o perfil existe, o formulário é preenchido com os dados salvos e a lista de compatibilidade é atualizada. Se o email estiver vazio ou não for encontrado, a página mostra um aviso.
