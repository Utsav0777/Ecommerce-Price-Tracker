import pandas as pd
import matplotlib.pyplot as plt

# Read cleaned data
df = pd.read_csv("data/cleaned_products.csv")

# Make sure numeric columns are numbers
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Reviews"] = pd.to_numeric(df["Reviews"], errors="coerce")

df = df.dropna(subset=["Price"])

# Create charts folder if it doesn't exist
import os
os.makedirs("dashboard/charts", exist_ok=True)

# Chart 1: Top 10 expensive laptops
top_10 = df.nlargest(10, "Price")

plt.figure(figsize=(10, 5))
plt.bar(top_10["Product Name"], top_10["Price"])
plt.title("Top 10 Expensive Laptops")
plt.xlabel("Laptop Name")
plt.ylabel("Price")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("dashboard/charts/top_10_expensive.png")
plt.show()

# Chart 2: Laptop price distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Price"], bins=10)
plt.title("Laptop Price Distribution")
plt.xlabel("Price")
plt.ylabel("Number of Laptops")
plt.tight_layout()
plt.savefig("dashboard/charts/price_distribution.png")
plt.show()

# Chart 3: Product reviews comparison
review_data = df.dropna(subset=["Reviews"]).nlargest(10, "Reviews")

plt.figure(figsize=(10, 5))
plt.bar(review_data["Product Name"], review_data["Reviews"])
plt.title("Top 10 Most Reviewed Laptops")
plt.xlabel("Laptop Name")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("dashboard/charts/product_reviews.png")
plt.show()

print("All charts created successfully!")
