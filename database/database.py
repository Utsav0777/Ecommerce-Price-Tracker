
import sqlite3
import pandas as pd

# Read cleaned product data
df = pd.read_csv("data/cleaned_products.csv")

# Connect to SQLite database
connection = sqlite3.connect("database/products.db")

# Store products in a database table
df.to_sql(
    "products",
    connection,
    if_exists="replace",
    index=False
)

print("Products stored successfully!")

# Display stored products
result = pd.read_sql_query(
    "SELECT * FROM products",
    connection
)

print(result)

connection.close()
