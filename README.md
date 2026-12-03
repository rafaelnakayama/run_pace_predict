# run_pace_predict

Projeto da disciplina de Estatistica II

## Ambiente virtual

Este projeto utiliza uv como gerenciador de pacotes, instale-o clicando [aqui](https://docs.astral.sh/uv/getting-started/installation/)

quando o uv estiver instalado basta rodar o comando abaixo dentro do repositorio para baixar as dependencias e criar o ambiente virtual.

```
uv sync
```

## Download do dataset

Depois de rodar 'uv sync' na raiz do projeto, execute o comando abaixo para baixar o dataset do kaggle em seguida criar a tabela com os dados filtrados.

```
uv run main.py
```

## Dataframe

```
https://www.kaggle.com/datasets/lucaseloi13/brazilian-road-race-results?utm_medium=social&utm_campaign=kaggle-dataset-share&utm_source=reddit
```

## Como trabalhar no repo

As tarefas ficam no [Kanban Board](https://github.com/users/rafaelnakayama/projects/2). Pegue uma issue em Ready, mova para In progress e crie uma branch a partir da `main`:

```
git switch main && git pull
git switch -c feat/nome-curto
```

Prefixo da branch e dos commits: `feat`, `fix`, `docs`, `chore` ou `refactor` (ex: `feat: add eda notebook`).

Abra o PR com `Closes #N` na descrição. O card anda sozinho no board e fecha no merge. O CI roda `ruff` e os testes em `tests/`; antes de subir, rode:

```
uvx ruff check . && uvx ruff format .
```

Ninguém faz merge do próprio PR sem uma aprovação.
