"""
Pipeline ETL modular: Extract -> Transform -> Load.

- Extract: lê o CSV bruto.
- Transform: limpa (nulos, duplicatas, tipos), normaliza texto, calcula receita.
- Load: grava numa tabela SQLite pronta para consumo (camada 'silver').

Rode:  python src/etl.py
"""
import logging
import sqlite3
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "dados" / "bruto" / "pedidos_bruto.csv"
DB = BASE / "dados" / "warehouse.db"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[logging.StreamHandler(),
              logging.FileHandler(BASE / "etl.log", encoding="utf-8")],
)
log = logging.getLogger("etl")

def extract(caminho: Path) -> pd.DataFrame:
    df = pd.read_csv(caminho)
    log.info("EXTRACT: %d linhas lidas de %s", len(df), caminho.name)
    return df

def transform(df: pd.DataFrame) -> pd.DataFrame:
    antes = len(df)
    df = df.drop_duplicates()
    log.info("TRANSFORM: %d duplicatas removidas", antes - len(df))

    df["customer"] = df["customer"].astype("string").str.strip().str.title()
    df = df.dropna(subset=["customer", "qty"])
    df["qty"] = df["qty"].astype(int)

    invalidos = (df["unit_price"] <= 0).sum()
    df = df[df["unit_price"] > 0]
    log.info("TRANSFORM: %d preços inválidos descartados", invalidos)

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])
    df["revenue"] = (df["qty"] * df["unit_price"]).round(2)

    df = df.rename(columns={
        "order_id": "id_pedido", "customer": "cliente", "product": "produto",
        "qty": "quantidade", "unit_price": "preco_unitario",
        "order_date": "data_pedido", "revenue": "receita",
    })
    log.info("TRANSFORM: %d linhas limpas restantes", len(df))
    return df.reset_index(drop=True)

def load(df: pd.DataFrame, db: Path, tabela: str = "pedidos") -> None:
    con = sqlite3.connect(db)
    df.to_sql(tabela, con, if_exists="replace", index=False)
    con.close()
    log.info("LOAD: %d linhas gravadas em %s (%s)", len(df), db.name, tabela)

def run():
    log.info("=== INÍCIO DO PIPELINE ETL ===")
    df = extract(RAW)
    df = transform(df)
    load(df, DB)
    log.info("=== PIPELINE CONCLUÍDO | receita total = R$ %.2f ===",
             df["receita"].sum())

if __name__ == "__main__":
    run()
