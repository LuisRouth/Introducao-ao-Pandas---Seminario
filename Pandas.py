import pandas as pd
import os
os.system("cls")

#O Pandas não é Python puro, ele é uma interface Python para uma estrutura feita em C (via NumPy)
#Sendo uma biblioteca que manipula dados
# Diferença: Python Puro usa loops (lento). Pandas usa processamento em bloco (rápido/C).

# -- 1. A FUNDAÇÂO(Serie e vetorização)

print("------ 1 - COMEÇO ---------------------")
notas = [5,6,9]
nomes = ["luis","Fernando","Julia"]
#A lista do python armazena os dados que não tem capacidade matematica(Vetorização), diferente do Pandas que possui
Serie= pd.Series(notas, index=nomes)
print (Serie)

# -- 2. DATAFRAME
# Regra: Todas as listas (arrays) DEVEM ter o mesmo comprimento (length)
# Se nomes tem 3 itens, notas e faltas também precisam ter 3.

print("------ 2 - DATAFRANE ---------------------")
dados = {"Aluno": nomes, "Nota": notas, "Faltas": [0,3,2]}
df = pd.DataFrame(dados)
print(df)

# -- 3.Leitura de Arquivos (Input/Output)
#O Pandas serve para tirar dados de arquivos e colocar na memória RAM (DataFrame).

print("------ 3 - CARREGAR ---------------------")
df_vendas = pd.read_csv("vendas.csv") # o Pandas usa uma o prefixo read_ junto com o tipo do arquivo
print(df_vendas)

# -- 4. Análise Exploratória (Inspecionar e Resumir)

# Head - ( .head() ) - Serve para olhar as primeiras linhas da tabela, geralmente para garantir se os dados estão corretos
print("------ 4 - PRIMEIROS ---------------------")
print(df_vendas.head(10))

# Describe -( .describe() ) - Calcula estatísticas matemáticas de todas as colunas
#Funcionando apenas para int e float
print("------ 4 - VALORES ---------------------")
print(df_vendas.describe())
"""
count: mostra os valores validos (tirando os valores vazios)
mean: media os valores (valores/ quantidade)
std: calcula a variadade dos valores comparado com a media(sendo 217 muito maior do que 175)
min e max: mostra os maiores e menores valores do arquivo
25%, 50%, 75%:  ordena do menor para o maior e o 50% mostra a mediana
"""

# -- 5. Filtragem de Dados (Selecionando o que importa)
# Técnica: Cria uma "Máscara" de Verdadeiro/Falso baseada numa condição.
# Sintaxe: DataFrame[ Condição ]
# O Pandas cruza a máscara com o índice e retorna apenas as linhas "True".

vendas_altas = df_vendas[df_vendas["Valor"] >= 400]
print("------ 5 - VENDAS ALTAS ---------------------")
print (vendas_altas)

# -- 6. Agrupamento (GroupBy)
# 1. Split: Divide os dados em grupos baseados na coluna "Produto".
# 2. Apply: Aplica a função de agregação .sum() (soma) na coluna "Valor".
# 3. Combine: Retorna uma nova estrutura onde "Produto" virou o INDEX.

print("------ 6 - SOMA DOS VALORES ---------------------")
vendas_produtos = df_vendas.groupby("Produto")["Valor"].sum()
print (vendas_produtos)