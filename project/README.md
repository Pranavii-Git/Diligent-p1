# E-Commerce Data Pipeline (Cursor A-SDLC)

## Overview

This project simulates an end-to-end analytics workflow:

- `scripts/generate_data.py` creates synthetic e-commerce CSV files using Faker.
- `scripts/ingest.py` loads those CSVs into `db/ecom.db` via pandas and SQLite.
- `scripts/query.py` executes `sql/join.sql`, which joins customers, orders, order_items, products, and payments to produce a consolidated report.

## Folder Structure

```
project/
├── data/           # generated CSV output
├── db/             # SQLite database file
├── scripts/        # Python utilities
│   ├── generate_data.py
│   ├── ingest.py
│   └── query.py
├── sql/
│   └── join.sql    # multi-table join
└── README.md
```

## Requirements

- Python 3.10+
- Pip packages: `faker`, `pandas`

Install:

```bash
pip install faker pandas
```

## How to Run

1. **Generate synthetic data**
   ```bash
   python scripts/generate_data.py
   ```
   Outputs five CSV files inside `data/`.

2. **Ingest CSVs into SQLite**
   ```bash
   python scripts/ingest.py
   ```
   Creates/overwrites `db/ecom.db` and loads tables named after each CSV file.

3. **Run analytical query**
   ```bash
   python scripts/query.py
   ```
   Reads `sql/join.sql`, executes the join, and prints the resulting dataframe (latest 20 rows).

## Notes

- Scripts have informative logging and validation for smoother execution.
- Re-running generation produces fresh randomized datasets; re-run ingestion afterward to refresh the database.

