import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3

URL = "https://web-scraping.dev/products"

response = requests.get(URL)
print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

data = []

products = soup.find_all("div", class_="row product")

for product in products:

    name_tag = product.find("h3")
    desc_tag = product.find("div", class_="short-description")  # FIXED
    price_tag = product.find("div", class_="col-2 price-wrap")   # parent div
    price_span = price_tag.find("span", class_="price") if price_tag else None  # real price

    name = name_tag.text.strip() if name_tag else "N/A"
    description = desc_tag.text.strip() if desc_tag else "No description"
    price = price_span.text.strip() if price_span else "N/A"

    data.append({
        "Name": name,
        "Description": description,
        "Price": price
    })

df = pd.DataFrame(data)

df.to_csv("products.csv", index=False)
print("CSV saved as products.csv")

df.to_excel("products.xlsx", index=False)
print("Excel saved as products.xlsx")

conn = sqlite3.connect("products.db")
df.to_sql("products", conn, if_exists="replace", index=False)
conn.close()
print("Database saved as products.db")
