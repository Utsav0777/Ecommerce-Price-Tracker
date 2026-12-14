import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("database/products.db")

# 1. Total products
total = pd.read_sql_query(
    "SELECT COUNT(*) AS total_products FROM products",
    connection
)
print("\nTotal Products:")
print(total)

# 2. Cheapest laptop
cheapest = pd.read_sql_query(
    "SELECT * FROM products ORDER BY Price ASC LIMIT 1",
    connection
)
print("\nCheapest Laptop:")
print(cheapest)

# 3. Most expensive laptop
expensive = pd.read_sql_query(
    "SELECT * FROM products ORDER BY Price DESC LIMIT 1",
    connection
)
print("\nMost Expensive Laptop:")
print(expensive)

# 4. Average price
average = pd.read_sql_query(
    "SELECT AVG(Price) AS average_price FROM products",
    connection
)
print("\nAverage Laptop Price:")
print(average)

# 5. Products with more than 10 reviews
popular = pd.read_sql_query(
    "SELECT * FROM products WHERE Reviews > 10",
    connection
)
print("\nProducts with More Than 10 Reviews:")
print(popular)

connection.close()
