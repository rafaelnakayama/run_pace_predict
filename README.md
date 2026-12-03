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

As tarefas ficam no [Kanban Board](https://github.com/users/rafaelnakayama/projects/2). Cada épico lista as etapas da sua área na ordem; issue com "blocked by" só começa quando a que bloqueia fechar.

1. Pegue uma issue sua em Ready e mova o card para In progress.
2. Crie a branch a partir da `main` atualizada:

   ```
   git switch main && git pull
   git switch -c feat/nome-curto
   ```

3. Commits com prefixo `feat`, `fix`, `docs`, `chore` ou `refactor` (ex: `feat: add eda notebook`). Mesmo prefixo no nome da branch.
4. Antes de subir, rode o mesmo lint do CI:

   ```
   uvx ruff check . && uvx ruff format .
   ```

5. Abra o PR com `Closes #N` e o "Como testar" preenchidos. O card anda sozinho no board e fecha no merge.
6. PR em draft é trabalho em andamento e não entra na revisão. Quando quiser revisão, marque "Ready for review" com o CI verde.
7. A revisão roda todo dia às 8h. PR pronto até esse horário é revisado no mesmo dia.
8. Responda cada comentário da revisão e suba a correção em commit novo. Nada de force push: a revisão seguinte olha só o que mudou.
9. Decisões (estratégia de split, stack do front, pergunta da série temporal) ficam registradas como comentário na issue, não no grupo.

Merge só com uma aprovação, feito por quem abriu o PR.
