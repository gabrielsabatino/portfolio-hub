# 🧹 ETL e Limpeza de Dados de Vendas

Atividade prática de **ETL (Extract, Transform, Load)** e limpeza de dados usando Python, Pandas e NumPy.

---

## 🎯 Objetivo

Transformar uma base de vendas "suja" em dados limpos e prontos para análise, tratando os problemas mais comuns em dados do mundo real:

- Linhas totalmente vazias
- Textos inconsistentes (espaços extras e capitalização)
- Valores monetários em formato brasileiro (`R$ 1.499,00`)
- Datas inválidas
- Registros duplicados
- Quantidades negativas

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **Pandas** — manipulação e limpeza de dados
- **NumPy** — operações numéricas
- **Jupyter / Google Colab** — notebook interativo

---

## 📁 Estrutura do Projeto

```
etl-vendas/
├── dados/
│   └── Vendas_Teste_ETL.csv   # Base bruta (com problemas propositais)
├── etl_vendas.ipynb           # Notebook original (Google Colab)
├── etl_vendas.py              # Versão em script Python
└── README.md                  # Este arquivo
```

> 💡 O notebook foi desenvolvido originalmente no Google Colab. A versão `.py`
> faz exatamente o mesmo pipeline, mas lendo o arquivo local em vez de exigir
> upload manual.

---

## 🚀 Como Executar

### Pré-requisitos

```bash
pip install pandas numpy
```

### Rodando o script

Na pasta do projeto:

```bash
python etl_vendas.py
```

### Rodando o notebook

Abra `etl_vendas.ipynb` no Jupyter ou no Google Colab e execute as células em ordem.

---

## 🔧 Etapas do Pipeline

| # | Etapa | Técnica |
|---|-------|---------|
| 1 | **Extract** — leitura da base bruta | `pd.read_csv` |
| 2 | Remoção de linhas totalmente vazias | `dropna(how="all")` |
| 3 | Padronização de texto (cidades) | `.str.strip()`, `.str.title()` |
| 4 | Conversão de moeda para número | `.str.replace()` + `pd.to_numeric` |
| 5 | Correção de datas inválidas | `pd.to_datetime(errors="coerce")` |
| 6 | Remoção de duplicados | `drop_duplicates()` |
| 7 | Correção de quantidades negativas | `.loc[]` com máscara booleana |
| 8 | **Load** — exportação da base limpa | `to_csv` |

---

## 💡 Aprendizados

Esta atividade demonstra:

- ✅ Leitura de dados com Pandas
- ✅ Tratamento de valores nulos e vazios
- ✅ Limpeza e padronização de strings
- ✅ Conversão de tipos (texto → número, texto → data)
- ✅ Remoção de duplicados
- ✅ Correção de valores inválidos com máscaras booleanas

---

## 🔄 Próximos Passos

- [ ] Validar dados com regras de negócio (ex.: valores mínimos)
- [ ] Registrar um log das transformações aplicadas
- [ ] Adicionar uma etapa de análise exploratória sobre os dados já tratados

---

## 👤 Autor

**Gabriel Sabatino**

- GitHub: [@gabrielsabatino](https://github.com/gabrielsabatino)
- LinkedIn: [Gabriel Sabatino](https://linkedin.com/in/gabriel-sabatino-10b9b340b)

---

⬅️ [Voltar ao repositório principal](../../README.md)
