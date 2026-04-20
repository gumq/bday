import cloudscraper
from bs4 import BeautifulSoup

def get_movies():
    url = "https://hh3dhay.online/"

    scraper = cloudscraper.create_scraper()
    html = scraper.get(url).text

    soup = BeautifulSoup(html, "html.parser")

    movies = []

    # DEBUG: in thử HTML
    # print(soup.prettify()[:1000])

    items = soup.select("div.item")  # đổi selector

    for m in items:
        title = m.select_one("h3")
        ep = m.select_one(".episode")

        if not title or not ep:
            continue

        name = title.text.strip()
        ep_text = ep.text.strip()

        try:
            current = int(ep_text.split("/")[0])
        except:
            continue

        movies.append({
            "name": name,
            "current_episode": current
        })

    return movies