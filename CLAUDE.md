# Projeto — Sistema de Notas

CLI de notas para uma disciplina: cadastro de aluno, lançamento de 3
avaliações, cálculo de média ponderada e classificação da situação final.

## Stack
Python 3.12 · pytest · sem dependências externas.

## Convenções
- Um módulo por responsabilidade, dentro do pacote `notas/`.
- Nomes de variáveis, funções e mensagens ao usuário em português.
- Toda função pública tem docstring e teste correspondente em `tests/`.
- Persistência em CSV local (`alunos.csv`) — sem banco de dados, sem rede.

## Comandos
- Testar: `pytest -q`
- Rodar:  `python -m notas`

## Nunca
- Não versionar dados de alunos reais.
- Não instalar dependência sem perguntar antes.
- Não commitar `alunos.csv` nem qualquer arquivo `.env`.
