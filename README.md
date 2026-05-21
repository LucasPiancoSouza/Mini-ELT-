# Mini ETL - Smartphone Usage Analysis

Projeto de ETL desenvolvido em Python utilizando Pandas e SQLite.

## Objetivo

O projeto realiza um processo de ETL (Extract, Transform and Load) utilizando uma base de dados sobre uso de smartphones e nível de vício digital.

## Tecnologias utilizadas

- Python
- Pandas
- SQLite

## Etapas do ETL

### Extract
Leitura do arquivo CSV contendo os dados brutos.

### Transform
Tratamento e limpeza dos dados:
- identificação de valores nulos
- análise das colunas
- preenchimento inteligente da coluna `addiction_level`
- categorização baseada no tempo de uso diário

### Load
Os dados tratados serão salvos em:
- CSV processado
- banco de dados SQLite

## Estrutura do projeto

```txt
mini-etl/
│
├── data/
│   ├── bruto/
|   |   ├── Bruto.csv
│   └── processado/
|       ├── smartphone_processado.csv
│
├── database/
|    ├── smartphone.db
|
├── src/
|    ├── main.py
|
└── README.md
