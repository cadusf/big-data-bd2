# Big Data – Experimento Prático

Projeto desenvolvido para a disciplina de Banco de Dados II, do curso de Sistemas de Informação.

## Objetivo

Demonstrar conceitos de Big Data por meio de um experimento prático que gera dados simulados de vendas de comércio eletrônico e compara diferentes tecnologias de processamento.

O experimento utiliza conjuntos de 1 milhão, 5 milhões e 10 milhões de registros.

## Tecnologias utilizadas

- Python
- NumPy
- pandas
- Apache Spark (PySpark)
- Java
- CSV
- Parquet

## Arquivos do projeto

- `gerar_dados.py`: gera os dados simulados de vendas e salva em formato CSV.
- `benchmark.py`: executa os testes de desempenho utilizando pandas, Spark DataFrame, Spark RDD e Parquet.

## Instalação

É necessário ter Python e Java instalados no computador.

Instale as bibliotecas com o comando:

```bash
pip install -r requirements.txt
```

## Como executar

Primeiro, gere uma base de dados. Por exemplo, para gerar 1 milhão de registros:

```bash
python gerar_dados.py 1000000 vendas_1m.csv
```

Depois, execute o experimento:

```bash
python benchmark.py vendas_1m.csv
```

Para testar outros volumes, utilize:

```bash
python gerar_dados.py 5000000 vendas_5m.csv
python benchmark.py vendas_5m.csv

python gerar_dados.py 10000000 vendas_10m.csv
python benchmark.py vendas_10m.csv
```

## Testes realizados

O experimento compara cinco configurações:

1. pandas utilizando CSV.
2. Spark DataFrame utilizando CSV.
3. Spark RDD utilizando o modelo MapReduce.
4. Conversão dos dados de CSV para Parquet.
5. Spark DataFrame utilizando Parquet.

São analisados os tempos de execução e os tamanhos dos arquivos gerados.

## Disciplina

Banco de Dados II – Sistemas de Informação.