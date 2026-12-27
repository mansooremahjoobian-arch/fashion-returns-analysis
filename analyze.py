"""Reproduce the synthetic fashion returns analysis with Python and SQLite."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
QUERIES = {
    "style_kpis": "SELECT * FROM style_kpis ORDER BY after_returns_rank, style",
    "category_kpis": "SELECT * FROM category_kpis ORDER BY sales_after_returns_eur DESC",
    "satin_sensitivity": "SELECT * FROM satin_sensitivity ORDER BY target_rate_pct DESC",
}

def load_database(data=ROOT / "data" / "styles.csv"):
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE styles (
       style TEXT PRIMARY KEY, category TEXT NOT NULL, price_eur INTEGER CHECK(price_eur>0),
       units_sold INTEGER CHECK(units_sold>0),
       units_returned INTEGER CHECK(units_returned BETWEEN 0 AND units_sold)
    )""")
    with data.open(newline="") as file:
        reader = csv.DictReader(file)
        conn.executemany("INSERT INTO styles VALUES (?,?,?,?,?)",
            ((r["style"], r["category"], int(r["price_eur"]), int(r["units_sold"]),
              int(r["units_returned"])) for r in reader))
    conn.executescript((ROOT/"sql"/"analysis.sql").read_text())
    return conn

def analyze(output=ROOT / "outputs"):
    output.mkdir(parents=True, exist_ok=True)
    with load_database() as conn:
        for name, query in QUERIES.items():
            cursor = conn.execute(query)
            with (output/f"{name}.csv").open("w", newline="") as file:
                writer = csv.writer(file, lineterminator="\n")
                writer.writerow([c[0] for c in cursor.description])
                writer.writerows(cursor)

if __name__ == "__main__":
    analyze()
