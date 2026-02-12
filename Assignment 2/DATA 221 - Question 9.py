import requests
from bs4 import BeautifulSoup
import csv

url = "https://en.wikipedia.org/wiki/Machine_learning"

content = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}).text
soup = BeautifulSoup(content, 'html5lib')

content_div = soup.find("div", id="mw-content-text")
tables = content_div.find_all("table")

for table in tables:
    rows = table.find_all("tr")
    data_rows = []

    for row in rows:
        cells = row.find_all("td")
        if cells:
            data_rows.append(row)

    if len(data_rows) >= 3:
        target_table = table
        break

rows = target_table.find_all("tr")

header = []

first_row = rows[0].find_all("th")

if first_row:
    header = [th.get_text(strip = True) for th in first_row]

else:
    max_columns = max(len(row.find_all(["td", "th"])) for row in rows)
    header =[f"col{i+1}" for i in range(max_columns)]


data = []

for row in rows:
    cells = row.find_all(["td", "th"])
    row_data = [cell.get_text(strip = True) for cell in cells]

    while len(row_data) < len(header):
        row_data.append("")

        data.append(row_data)

with open("wiki_table.csv", "w", newline = "", encoding = "utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

