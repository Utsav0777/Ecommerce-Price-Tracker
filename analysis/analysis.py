
import pandas as pd

# Read scraped CSV file
df = pd.read_csv("data/products.csv")

print("Original Data:")
print(df)

# Remove duplicate products
df = df.drop_duplicates(subset=["Product Name"])

# Remove rows with missing product names or prices
df = df.dropna(subset=["Product Name", "Price"])

# Convert price from text to number
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Remove invalid prices
df = df.dropna(subset=["Price"])

# Convert reviews into numbers
df["Reviews"] = pd.to_numeric(df["Reviews"], errors="coerce").fillna(0)

# Save cleaned data
df.to_csv("data/cleaned_products.csv", index=False)

print("\nCleaned Data:")
print(df)

print("\nData cleaning completed!")
print("Total clean products:", len(df))
