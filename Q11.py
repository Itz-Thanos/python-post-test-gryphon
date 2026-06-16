import requests
from bs4 import BeautifulSoup
import json

url = "https://quotes.toscrape.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes= soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")

print("Einstein Quotes:")
print("-----------------")

count = 1
for quote, author in zip(quotes, authors):
    if author.text == "Albert Einstein":
        print(f"{count}: {quote.text}")
        count += 1
with open("quotes.json", "w") as f:
    json.dump([q.text for q in quotes], f, indent=4)

print("total number of quotes =", len(quotes))
