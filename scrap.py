import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL to scrape
url = "https://books.toscrape.com/"

# Send GET request
response = requests.get(url)
response.raise_for_status()   # stops if error occurs

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Empty lists to store data
names = []
prices = []
ratings = []

# Scraping logic
books = soup.find_all("article", class_="product_pod")

for book in books:
    name = book.h3.a["title"]
    price = book.find("p", class_="price_color").text.replace("£", "")
    rating = book.p["class"][1]   # Example: "Three", "Five", etc.

    names.append(name)
    prices.append(price)
    ratings.append(rating)

# Create dataframe
df = pd.DataFrame({
    "Name": names,
    "Price": prices,
    "Rating": ratings
})

print(df.head())
df.to_csv("books.csv", index=False)
print("\nCSV file saved as books.csv")
