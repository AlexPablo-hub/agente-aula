# Sistema de Notas

CLI para uma disciplina: cadastra alunos, lança 3 avaliações, calcula a
média ponderada (pesos 3, 3, 4) e classifica a situação de cada um
(aprovado / exame / reprovado). Persiste os dados em um arquivo CSV local
— sem banco de dados, sem rede.

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows (PowerShell): .venv\Scripts\Activate.ps1
pip install pytest
python -m notas
```

## Testes

```bash
pytest -q
```

## Exemplo de uso

```
=== Sistema de Notas ===
1. Cadastrar aluno
2. Lançar notas
3. Remover aluno
4. Listar turma
5. Sair

Escolha uma opção: 1
Matrícula: 001
Nome: Ana Souza
Aluno Ana Souza cadastrado.

Escolha uma opção: 2
Matrícula: 001
Nota 1: 8
Nota 2: 6
Nota 3: 9
Média: 7.80 — Situação: aprovado

Escolha uma opção: 4
Matrícula   Nome                Média   Situação
001         Ana Souza           7.80    aprovado

Escolha uma opção: 5
Até mais.
```

## Estrutura

- `notas/modelos.py` — entidade `Aluno`, média ponderada e classificação
- `notas/armazenamento.py` — leitura/escrita do CSV
- `notas/servico.py` — regras de negócio (cadastrar, remover, lançar notas, listar)
- `notas/cli.py` — menu interativo de terminal
- `tests/` — testes com pytest
