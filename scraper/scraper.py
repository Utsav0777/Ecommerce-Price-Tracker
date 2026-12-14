
import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = soup.select("div.product-wrapper")

product_data = []

for product in products:

    name = product.select_one("a.title")
    price = product.select_one("h4.price")
    reviews = product.select_one("p.review-count")

    if name and price:
        product_data.append({
            "Product Name": name.get_text(strip=True),
            "Price": price.get_text(strip=True),
            "Reviews": reviews.get_text(strip=True) if reviews else "0"
        })

# Convert data into a DataFrame
df = pd.DataFrame(product_data)

# Save CSV inside the data folder
df.to_csv("data/products.csv", index=False)

print("Total Products:", len(df))
print("CSV file created successfully!")
