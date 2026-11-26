from fastapi import FastAPI
import sqlite3
import uvicorn

app = FastAPI()


conn = sqlite3.connect("products.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10,2),
    release_year INTEGER,
    stock INTEGER DEFAULT 0
)
""")


cursor.execute("SELECT COUNT(*) FROM products")

if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO products (name, category, price, release_year, stock)
    VALUES (?, ?, ?, ?, ?)
    """, [
        ("iPhone 15", "Смартфон", 450000.00, 2023, 10),
        ("MacBook Air M2", "Ноутбук", 620000.00, 2022, 4),
        ("Sony WH-1000XM5", "Құлаққап", 180000.50, 2023, 0),
        ("iPad Pro", "Планшет", 510000.00, 2024, 6),
        ("Apple Watch Series 9", "Смарт-сағат", 230000.00, 2023, 15)
    ])

conn.commit()
conn.close()



@app.get("/products")
def get_goods():
    conn = sqlite3.connect("products.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    products = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return products


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)