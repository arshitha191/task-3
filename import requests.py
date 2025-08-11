import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/115.0.0.0 Safari/537.36"
}
response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.find_all(["h1", "h2", "h3"])
    headlines_list = [headline.get_text(strip=True) for headline in headlines if headline.get_text(strip=True)]
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, headline in enumerate(headlines_list, start=1):
            file.write(f"{i}. {headline}\n")
    print(f"✅ {len(headlines_list)} headlines saved to headlines.txt")
