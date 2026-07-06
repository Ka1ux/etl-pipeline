"""Testes de integração do pipeline ETL: fonte -> transform -> warehouse."""
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable


def _run(script):
    r = subprocess.run([PY, script], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, f"{script} falhou:\n{r.stderr}"


def test_etl_completo():
    _run("src/gerar_fonte.py")
    _run("src/etl.py")
    db = ROOT / "dados" / "warehouse.db"
    assert db.exists()
    con = sqlite3.connect(db)
    n = con.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0]
    # a transformacao deve descartar precos invalidos (<= 0)
    invalidos = con.execute("SELECT COUNT(*) FROM pedidos WHERE preco_unitario <= 0").fetchone()[0]
    receita = con.execute("SELECT SUM(receita) FROM pedidos").fetchone()[0]
    con.close()
    assert n > 0
    assert invalidos == 0
    assert receita > 0
