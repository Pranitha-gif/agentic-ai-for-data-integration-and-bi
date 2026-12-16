"""SQLite warehouse that integrates sales and customer data."""
import sqlite3


def build(sales, customers):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE customers(customer_id TEXT PRIMARY KEY, name TEXT, region TEXT)")
    db.execute("CREATE TABLE sales(order_id TEXT PRIMARY KEY, customer_id TEXT,"
               " order_date TEXT, product TEXT, amount REAL)")
    db.executemany("INSERT INTO customers VALUES(:customer_id,:name,:region)", customers)
    db.executemany("INSERT INTO sales VALUES(:order_id,:customer_id,:order_date,:product,:amount)", sales)
    db.execute("""CREATE VIEW integrated AS
        SELECT s.*, COALESCE(c.name,'Unknown') AS customer,
               COALESCE(c.region,'Unknown') AS region
        FROM sales s LEFT JOIN customers c USING(customer_id)""")
    return db
