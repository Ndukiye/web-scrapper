from bs4 import BeautifulSoup
import requests

for i in range(1,50):
    response = requests.get(f'https://books.toscrape.com/catalogue/page-{i}.html')
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "lxml")
    books = soup.find_all("h3")
    prices = soup.find_all(class_="price_color")

    for i, title in enumerate(books):
        print(f'{title.a["title"]} - {prices[i].text}')

