import csv
import requests
from bs4 import BeautifulSoup

rows = []

for page in range(1, 51):
    URL = f"https://books.toscrape.com/catalogue/page-{page}.html"
    res = requests.get(URL, timeout=10)
    res.encoding = "utf-8"
    soup = BeautifulSoup(res.text, "html.parser")

    for item in soup.select("article.product_pod"):
        title = item.h3.a["title"]
        price = item.select_one(".price_color").text
        price = float(price.replace("£", ""))
        rows.append([title, price])

    print(f"Page {page} done")

with open("prices.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["title", "price"])
    writer.writerows(rows)

print(f"Saved {len(rows)} items")