"""
Generate synthetic e-commerce dataset as CSV files.

Usage:
    python scripts/generate_data.py
"""

from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

from faker import Faker

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        raise ValueError(f"No rows provided for {path.name}")

    fieldnames = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def generate_data() -> None:
    fake = Faker()
    Faker.seed(42)
    random.seed(42)

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    num_customers = random.randint(50, 120)
    num_products = random.randint(40, 100)
    num_orders = random.randint(80, 220)

    customers = []
    for cid in range(1, num_customers + 1):
        first = fake.first_name()
        last = fake.last_name()
        customers.append(
            {
                "customer_id": cid,
                "first_name": first,
                "last_name": last,
                "customer_name": f"{first} {last}",
                "email": fake.unique.email(),
                "phone": fake.phone_number(),
                "signup_date": fake.date_between(
                    start_date="-3y", end_date="today"
                ).isoformat(),
            }
        )

    products = []
    for pid in range(1, num_products + 1):
        products.append(
            {
                "product_id": pid,
                "product_name": fake.catch_phrase(),
                "category": fake.word().title(),
                "unit_price": round(random.uniform(10, 500), 2),
            }
        )

    orders = []
    order_items = []
    payments = []

    order_id = 1
    order_item_id = 1
    payment_id = 1

    for _ in range(num_orders):
        customer = random.choice(customers)
        order_date = fake.date_time_between(start_date="-1y", end_date="now")
        status = random.choice(["pending", "shipped", "delivered", "cancelled"])
        orders.append(
            {
                "order_id": order_id,
                "customer_id": customer["customer_id"],
                "order_date": order_date.strftime("%Y-%m-%d %H:%M:%S"),
                "status": status,
            }
        )

        items_for_order = random.randint(1, 5)
        order_total = 0.0
        for _ in range(items_for_order):
            product = random.choice(products)
            qty = random.randint(1, 5)
            unit_price = product["unit_price"]
            order_total += qty * unit_price
            order_items.append(
                {
                    "order_item_id": order_item_id,
                    "order_id": order_id,
                    "product_id": product["product_id"],
                    "qty": qty,
                    "unit_price": unit_price,
                }
            )
            order_item_id += 1

        payment_status = "paid" if status in {"shipped", "delivered"} else random.choice(
            ["paid", "pending", "failed"]
        )
        payments.append(
            {
                "payment_id": payment_id,
                "order_id": order_id,
                "payment_method": random.choice(["card", "paypal", "bank_transfer"]),
                "payment_status": payment_status,
                "amount": round(order_total, 2),
                "payment_date": (
                    datetime.strptime(orders[-1]["order_date"], "%Y-%m-%d %H:%M:%S")
                    + timedelta(hours=random.randint(1, 72))
                ).strftime("%Y-%m-%d %H:%M:%S"),
            }
        )

        order_id += 1
        payment_id += 1

    datasets = {
        "customers.csv": customers,
        "products.csv": products,
        "orders.csv": orders,
        "order_items.csv": order_items,
        "payments.csv": payments,
    }

    for filename, rows in datasets.items():
        output_path = DATA_DIR / filename
        write_csv(output_path, rows)
        print(f"Generated {filename} with {len(rows)} rows at {output_path}")


if __name__ == "__main__":
    generate_data()

