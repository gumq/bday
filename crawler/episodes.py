import cloudscraper
from bs4 import BeautifulSoup

def get_episodes(movie_url):
    scraper = cloudscraper.create_scraper()
    html = scraper.get(movie_url).text

    soup = BeautifulSoup(html, "html.parser")

    episodes = []

    for ep in soup.select(".episode a"):
        name = ep.text.strip()
        link = ep["href"]

        try:
            number = int(name.replace("Tập", "").strip())
        except:
            continue

        episodes.append({
            "episode": number,
            "url": link
        })

    return sorted(episodes, key=lambda x: x["episode"])