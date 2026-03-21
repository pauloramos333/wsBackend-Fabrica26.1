# GameShelf

Esse é o meu projeto desenvolvido em Django para o processo seletivo da **Fábrica de Software**.

A ideia do sistema é funcionar como um catálogo de jogos, onde eu posso cadastrar categorias, jogos e avaliações, além de consumir uma API externa gratuita para exibir jogos no sistema.

Escolhi esse tema porque gosto da área de jogos e achei que seria uma forma mais interessante de praticar e colocar em prática o que foi ensinado durante o workshop.

## O que o sistema faz

Atualmente, o projeto permite:

- cadastrar categorias
- cadastrar jogos
- cadastrar avaliações
- listar os dados cadastrados
- editar registros
- excluir registros
- consumir uma API externa de jogos
- exibir jogos vindos dessa API em uma página do sistema

## Estrutura do sistema

O projeto foi organizado com 3 entidades principais:

### Categoria
Usada para organizar os jogos por tipo ou gênero.

### Jogo
Representa os jogos cadastrados no sistema.

### Avaliacao
Representa a avaliação de um jogo.

## Tecnologias utilizadas

Nesse projeto eu usei:

- Python
- Django
- SQLite
- HTML
- CSS
- Requests

## API externa utilizada

- FreeToGame API

## Como executar o projeto

Depois de clonar o repositório, siga estes passos:

### 1 .Entrar na pasta do projeto
### 2 .Criar e ativar o ambiente virtual
### 3 .Instalar as depedências
### 4 .Rodar as migrações 
### 5 .Iniciar o servidor
### 6 .Abrir o navegador
### 7. Acessar o painel admnistrativo

## Funcionalidades extras

Além das páginas do sistema, o projeto também possui uma API com autenticação por token.

### Endpoints da API

- `/api/token/`
- `/api/categorias/`
- `/api/jogos/`
- `/api/avaliacoes/`

### Autenticação

Para gerar o token, é necessário enviar `username` e `password` para a rota `/api/token/`.  
Depois disso, o token pode ser usado nas rotas protegidas da API.

```bash
cd WSBackend-Fabrica26.1/projetofinal