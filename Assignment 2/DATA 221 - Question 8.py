import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Data_science"
content = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}).text

soup = BeautifulSoup(content, 'html5lib')

content_div = soup.find("div", id="mw-content-text")

headings = []

if content_div:
    for h2 in content_div.find_all("h2"):
        text = h2.text.replace("[edit]", "").strip()

        if any(word.lower() in text.lower() for word in ["References", "External", "See also", "Notes"]):
            continue

        headings.append(text)

with open("headings.txt", "w", encoding = "utf-8") as file:
    for heading in headings:
        file.write(heading + "\n")




