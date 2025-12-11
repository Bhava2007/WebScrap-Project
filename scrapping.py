import requests
from bs4 import BeautifulSoup

response = requests.get("https://books.toscrape.com/")
response.encoding = 'utf-8'

soup = BeautifulSoup(response.text, 'html.parser')
books = soup.find_all('article', class_="product_pod")

for book in books:
    
    name = book.find('h3').a['title']
    print("Name:", name)

    
    price = book.find('p', class_='price_color').text.replace('£', '')
    print("Price:", price)

   
    rating = book.find('p', class_="star-rating")
    rating_text = rating["class"][1]  
    print("Rating:", rating_text)

