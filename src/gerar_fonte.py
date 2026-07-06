"""Simula uma fonte 'suja': gera um CSV bruto com nulos, duplicatas e ruído."""
import numpy as np
import pandas as pd
from pathlib import Path

RNG = np.random.default_rng(11)
N = 5000
RAW = Path(__file__).resolve().parent.parent / "dados" / "bruto"
RAW.mkdir(parents=True, exist_ok=True)

def gerar():
    df = pd.DataFrame({
        "order_id": np.arange(1, N + 1),
        "customer": RNG.choice(["  Ana", "BRUNO", "carla ", "Diego", None], N),
        "product": RNG.choice(["Mouse", "Teclado", "Monitor", "Webcam"], N),
        "qty": RNG.integers(1, 6, N).astype(float),
        "unit_price": RNG.uniform(20, 800, N).round(2),
        "order_date": pd.to_datetime("2024-01-01")
        + pd.to_timedelta(RNG.integers(0, 365, N), unit="D"),
    })

    df.loc[RNG.choice(N, 200, replace=False), "qty"] = np.nan
    df.loc[RNG.choice(N, 150, replace=False), "unit_price"] = -1
    df = pd.concat([df, df.sample(120, random_state=1)])
    df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")

    destino = RAW / "pedidos_bruto.csv"
    df.to_csv(destino, index=False)
    print(f"Fonte bruta gerada: {destino} ({len(df)} linhas, com sujeira proposital)")

if __name__ == "__main__":
    gerar()
