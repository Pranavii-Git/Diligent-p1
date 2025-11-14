"""
Execute the join query and print the results.

Usage:
    python scripts/query.py
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "db" / "ecom.db"
SQL_PATH = ROOT_DIR / "sql" / "join.sql"


def run_join_query() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"SQLite database not found at {DB_PATH}")
    if not SQL_PATH.exists():
        raise FileNotFoundError(f"SQL file not found at {SQL_PATH}")

    with SQL_PATH.open("r", encoding="utf-8") as file:
        query = file.read()

    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query(query, conn)
        print(df)
    finally:
        conn.close()


if __name__ == "__main__":
    run_join_query()

