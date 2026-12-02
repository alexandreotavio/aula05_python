# Calculadora de IMC com banco de dados

Aplicacao de terminal em Python que calcula o IMC (Indice de Massa Corporal) dos pacientes
e salva todos os calculos em um banco de dados SQLite.

## Funcionalidades

- Calcular o IMC de um paciente (nome, peso e altura) e mostrar a classificacao
- Salvar automaticamente cada calculo no banco (`imc.db`)
- Listar todos os calculos feitos
- Buscar os calculos de um paciente pelo nome
- Excluir um calculo pelo ID

## Classificacao usada

| IMC            | Classificacao      |
|----------------|--------------------|
| menor que 18,5 | Abaixo do peso     |
| 18,5 a 24,9    | Peso normal        |
| 25 a 29,9      | Sobrepeso          |
| 30 a 34,9      | Obesidade grau I   |
| 35 a 39,9      | Obesidade grau II  |
| 40 ou mais     | Obesidade grau III |

## Como executar

Precisa apenas do Python 3 instalado (o SQLite ja vem junto com o Python, nao precisa instalar nada).

```
python imc.py
```

O arquivo `imc.db` e criado automaticamente na primeira execucao.

## Banco de dados

Tabela `calculos`:

| Coluna        | Tipo    |
|---------------|---------|
| id            | INTEGER |
| nome          | TEXT    |
| peso          | REAL    |
| altura        | REAL    |
| imc           | REAL    |
| classificacao | TEXT    |
| data          | TEXT    |
