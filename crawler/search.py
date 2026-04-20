import cloudscraper
from bs4 import BeautifulSoup
import urllib.parse

def search_movie(keyword):
    scraper = cloudscraper.create_scraper()

    query = urllib.parse.quote_plus(keyword)
    url = f"https://yanhh3d.net/search?keysearch={query}"

    res = scraper.get(url)

    print("STATUS:", res.status_code)

    soup = BeautifulSoup(res.text, "html.parser")

    results = []

    # selector phổ biến của site kiểu này
    for item in soup.select(".movie-item, .item, .film-item"):
        a = item.select_one("a")

        if not a:
            continue

        name = a.get("title") or a.text.strip()
        link = a.get("href")

        if name and link:
            results.append({
                "name": name.strip(),
                "url": link
            })

    return results