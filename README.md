# 🛠️ Pipeline ETL (Extract · Transform · Load)

![CI](https://github.com/Ka1ux/etl-pipeline/actions/workflows/ci.yml/badge.svg) ![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green)

Projeto de **Engenharia de Dados**: um pipeline ETL modular que lê dados brutos
"sujos", limpa, transforma e carrega em um data warehouse local (SQLite),
pronto para consumo por analistas.

> Vaga alvo: **Engenheiro de Dados Júnior**

## 🎯 Objetivo
Dados brutos raramente vêm limpos. Este projeto demonstra o padrão clássico de
ETL com código organizado em funções, **logging** de cada etapa e uma camada
final confiável (*silver*).

## 🧰 Stack
`Python` · `pandas` · `SQLite` · `logging`

## 🔄 Fluxo do pipeline
```
   pedidos_bruto.csv               warehouse.db
   (nulos, duplicatas,   ─────►   ┌──────────┐   ─────►   tabela `pedidos`
    preços inválidos)     EXTRACT │ TRANSFORM │   LOAD     (limpa, tipada,
                                  └──────────┘             com receita)
```

Etapas do `transform`:
1. Remove duplicatas.
2. Normaliza texto do cliente (`strip` + `title`) e descarta nulos.
3. Descarta preços inválidos (≤ 0) e converte tipos.
4. Converte datas e calcula a coluna `receita`.

## 📁 Estrutura
```
5-pipeline-etl/
├── src/
│   ├── gerar_fonte.py   # cria o CSV bruto (com sujeira proposital)
│   └── etl.py           # extract() / transform() / load() + orquestração
├── dados/
│   ├── bruto/           # fonte crua
│   └── warehouse.db     # saída (SQLite)
└── requirements.txt
```

## ▶️ Como rodar
```bash
pip install -r requirements.txt
python src/gerar_fonte.py   # gera a fonte bruta
python src/etl.py           # roda o pipeline (gera logs em etl.log)
```

## 📊 Exemplo de execução
```
EXTRACT: 5120 linhas lidas
TRANSFORM: 120 duplicatas removidas
TRANSFORM: 114 preços inválidos descartados
TRANSFORM: 3735 linhas limpas restantes
LOAD: 3735 linhas gravadas em warehouse.db
```

## 💡 Próximos passos
- Orquestração com Airflow / Prefect.
- Cargas incrementais (só o que mudou) e particionamento por data.

## 🧠 Habilidades demonstradas

- Construção de **pipeline ETL** (Extract / Transform / Load)
- Limpeza e padronização de dados
- **Logging** e código modular
- Carga de dados em banco (SQLite)

---

### 👤 Autor
**Kauã Barroso** — Estudante de Engenharia de Computação, focado em Dados e IA.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kau%C3%A3barroso/)
