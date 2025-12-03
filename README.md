# Introdução ao Pandas - Seminário

Este repositório contém os códigos e arquivos utilizados na apresentação sobre a biblioteca Pandas. O projeto demonstra os fundamentos da manipulação de dados em Python, comparando a performance do Python puro com a vetorização do Pandas.

## Sobre o Pandas

Conforme abordado no estudo:
- O Pandas não é Python puro; é uma interface para uma estrutura feita em C (via NumPy).
- **Diferença Principal:** Python puro usa loops (processamento mais lento), enquanto Pandas usa processamento em bloco/vetorização (processamento rápido).

## Conteúdo do Estudo

O script `Pandas.py` está dividido em 6 tópicos principais:

1. **A Fundação (Series):** Criação de arrays com índices nomeados e conceito de vetorização.
2. **DataFrame:** Estruturação de dados tabulares (linhas e colunas) a partir de dicionários.
3. **Leitura de Arquivos:** Carregamento de dados externos (`vendas.csv`) para a memória.
4. **Análise Exploratória:**
   - `head()`: Visualização das primeiras linhas.
   - `describe()`: Estatísticas descritivas (média, desvio padrão, quartis).
5. **Filtragem de Dados:** Seleção de dados baseada em condições (Máscaras Booleanas).
6. **Agrupamento (GroupBy):** Soma de valores agrupados por categorias de produtos.

## Arquivos no Repositório

- `Pandas.py`: O código fonte principal com os exemplos comentados.
- `vendas.csv`: Base de dados fictícia para os testes.
- `README.md`: Este arquivo de documentação.

## Pré-requisitos

É necessário ter o Python instalado.

Instalação da biblioteca necessária:

```
pip install pandas
```

## Como Executar
Certifique-se de que o arquivo vendas.csv esteja na mesma pasta que o script. Execute o comando ou apenas execute o codigo:
```
python Pandas.py
```
Exemplo dos Dados (vendas.csv)
O arquivo de entrada possui o seguinte formato:
```
Data,Produto,Valor
06/01,Mouse,50
12/18,Teclado,100
02/04,Mouse,50
07/25,Monitor,500
```