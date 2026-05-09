import requests 
from bs4 import BeautifulSoup
import csv

url = "http://books.toscrape.com"

res = requests.get(url)
res.raise_for_status()

soup = BeautifulSoup(res.text, "html.parser")

books = []

for book in soup.find_all("article", class_="product_pod"):
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text.strip()
    availability = book.find("p", class_="availability").text.strip()
    category = soup.find("ul", class_="breadcrumb").find_all("li")[-1].text.strip()
    
    books.append({
        "title": title,
        "price": price,
        "availability": availability,
        "category": category
    })

    with open("data/data.csv", "w", newline="", encoding="utf-8-sig") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["title", "price","availability", "category"])
        writer.writeheader()
        writer.writerows(books)

print("Donnees enregistrees dans data.csv")