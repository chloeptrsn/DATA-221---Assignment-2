import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/Data_science"

content = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}).text
soup = BeautifulSoup(content, 'html5lib')

title = soup.find('title')

if title:
    print('Page Title:', title.text.strip())

content_div = soup.find('div', id='mw-content-text')

if content_div:
    paragraph = content_div.find('p')

    while paragraph and len(paragraph.text.strip()) < 50:
        paragraph = paragraph.find_next_sibling('p')

    if paragraph:
        print('First Valid Paragraph:')
        print(paragraph.text.strip())


