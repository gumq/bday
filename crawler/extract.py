import cloudscraper
from bs4 import BeautifulSoup
import re

# dùng 1 session chung
scraper = cloudscraper.create_scraper()


def get_play_url(episode_url):
    """
    Lấy link play-fb-v8 từ trang tập
    """
    print(f"🔎 Fetch episode: {episode_url}")

    res = scraper.get(episode_url)
    html = res.text

    soup = BeautifulSoup(html, "html.parser")

    for btn in soup.select(".btn3dsv"):
        link = btn.get("data-src")

        if link and "play-fb-v8" in link:
            print(f"🎯 Found play url: {link}")
            return link

    print("❌ Không tìm thấy play url")
    return None


def resolve_m3u8(play_url):
    """
    Từ play_url -> tìm m3u8 trong HTML (nếu có)
    """
    print(f"🔎 Resolve play page: {play_url}")

    res = scraper.get(play_url)
    html = res.text

    # --- Cách 1: tìm trong jwplayer config ---
    matches = re.findall(r'file:\s*"(https.*?\.m3u8)"', html)

    if matches:
        print(f"✅ Found JWPlayer m3u8: {matches[0]}")
        return matches[0]

    # --- Cách 2: tìm tất cả m3u8 ---
    matches = re.findall(r'https.*?\.m3u8', html)

    if matches:
        print(f"⚠️ Found m3u8 (fallback): {matches[0]}")
        return matches[0]

    print("❌ Không tìm thấy m3u8 trong play page")
    return None


def get_best_m3u8(episode_url):
    """
    Hàm chính:
    episode_url -> play_url -> m3u8
    """
    play_url = get_play_url(episode_url)

    if not play_url:
        return None

    m3u8 = resolve_m3u8(play_url)

    if not m3u8:
        print("❌ FAIL: không resolve được m3u8")
        return None

    print(f"🎉 FINAL M3U8: {m3u8}")
    return m3u8


# ================= TEST =================
if __name__ == "__main__":
    test_url = "https://yanhh3d.net/tien-nghich/tap-137"

    result = get_best_m3u8(test_url)

    print("\nRESULT:", result)