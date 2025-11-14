"""
Load CSV files from data/ into a SQLite database.

Usage:
    python scripts/ingest.py
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
DB_PATH = ROOT_DIR / "db" / "ecom.db"


def load_csvs_into_sqlite() -> None:
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    try:
        csv_files = sorted(DATA_DIR.glob("*.csv"))
        if not csv_files:
            raise FileNotFoundError(f"No CSV files found in {DATA_DIR}")

        for csv_file in csv_files:
            table_name = csv_file.stem
            print(f"Loading {csv_file.name} into table '{table_name}'...")
            df = pd.read_csv(csv_file)
            df.to_sql(table_name, conn, if_exists="replace", index=False)
            print(f"Finished loading {csv_file.name} ({len(df)} rows)")
    finally:
        conn.close()
        print(f"SQLite database saved at {DB_PATH}")


if __name__ == "__main__":
    load_csvs_into_sqlite()

