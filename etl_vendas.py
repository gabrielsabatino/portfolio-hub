"""
============================================================
ETL E LIMPEZA DE DADOS DE VENDAS
============================================================
Projeto: ETL de Vendas
Autor: Gabriel Sabatino
Data: 2026
Descrição: Pipeline de limpeza e tratamento (ETL) de uma
           base de vendas "suja", usando Pandas e NumPy.
           Trata valores monetários, datas inválidas,
           textos inconsistentes, duplicados e valores
           negativos.
============================================================
"""

import pandas as pd
import numpy as np

# ------------------------------------------------------------
# 1. EXTRACT — Leitura dos dados brutos
# ------------------------------------------------------------
print("=" * 60)
print("ETL DE VENDAS - PORTFOLIOHUB")
print("=" * 60)

# Lê a base bruta. No notebook original o arquivo era um .xlsx
# enviado via upload no Google Colab; aqui usamos um CSV de
# exemplo com os mesmos problemas propositais.
df = pd.read_csv("dados/Vendas_Teste_ETL.csv")
print(f"\n✓ Dados carregados: {df.shape[0]} linhas, {df.shape[1]} colunas")
print("\nImpressão da tabela original:")
print(df.head())

# ------------------------------------------------------------
# 2. TRANSFORM — Limpeza e tratamento
# ------------------------------------------------------------

# 2.1 Remove linhas onde TODAS as colunas estão vazias
df = df.dropna(how="all")
print(f"\n✓ Após remover linhas totalmente vazias: {df.shape[0]} linhas")

# 2.2 Padroniza a coluna de cidade (texto)
#     - converte para string
#     - remove espaços extras nas pontas
#     - padroniza capitalização (Ex.: "SÃO PAULO" -> "São Paulo")
df["cidade"] = df["cidade"].astype("string").str.strip()
df["cidade"] = df["cidade"].str.lower().str.title()
print("\n✓ Cidades padronizadas. Exemplos:")
print(df["cidade"].head(5).to_string(index=False))

# 2.3 Limpa o valor unitário (moeda brasileira -> número)
#     - remove o símbolo "R$"
#     - remove separador de milhar "."
#     - troca a vírgula decimal por ponto
#     - converte para número (valores inválidos viram NaN)
df["valor_unitario"] = df["valor_unitario"].astype("string")
df["valor_unitario"] = (
    df["valor_unitario"]
    .str.replace("R$", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", ".", regex=False)
)
df["valor_unitario"] = pd.to_numeric(df["valor_unitario"], errors="coerce")
print("\n✓ Valores unitários convertidos para número. Exemplos:")
print(df["valor_unitario"].head(5).to_string(index=False))

# 2.4 Corrige datas inválidas
#     Datas que não puderem ser interpretadas viram NaT (nulo).
df["data_venda"] = pd.to_datetime(df["data_venda"], errors="coerce", dayfirst=True)
print(f"\n✓ Datas inválidas encontradas (viraram nulo): {df['data_venda'].isna().sum()}")

# 2.5 Remove registros duplicados
duplicados = df.duplicated().sum()
df = df.drop_duplicates()
print(f"✓ Duplicados removidos: {duplicados}")

# 2.6 Corrige quantidades negativas (zera valores < 0)
neg = (df["quantidade"] < 0).sum()
df.loc[df["quantidade"] < 0, "quantidade"] = 0
print(f"✓ Quantidades negativas corrigidas: {neg}")

# ------------------------------------------------------------
# 3. LOAD — Resultado final
# ------------------------------------------------------------
print("\n" + "=" * 60)
print("DADOS TRATADOS - FORMATO FINAL")
print("=" * 60)
print(f"Linhas finais: {df.shape[0]} | Colunas: {df.shape[1]}")
print(df.head())

# Salva a base limpa para uso posterior (ex.: pela análise de vendas)
df.to_csv("dados/vendas_tratado.csv", index=False)
print("\n✓ Base tratada salva em: dados/vendas_tratado.csv")
print("\n✅ ETL concluído com sucesso!")
