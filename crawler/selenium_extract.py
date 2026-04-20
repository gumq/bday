from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time


def get_m3u8_with_selenium(url):
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # chạy ẩn
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=chrome_options)

    print("🔎 Opening page...")
    driver.get(url)

    # đợi JS load
    time.sleep(5)

    print("🔎 Scanning network logs...")

    logs = driver.get_log("performance")

    m3u8_links = []

    for log in logs:
        message = log["message"]

        if ".m3u8" in message:
            start = message.find("https")
            end = message.find(".m3u8") + 5

            link = message[start:end]

            if link not in m3u8_links:
                m3u8_links.append(link)

    driver.quit()

    if m3u8_links:
        print("✅ Found m3u8:", m3u8_links[0])
        return m3u8_links[0]

    print("❌ Không tìm thấy m3u8")
    return None


# test
if __name__ == "__main__":
    url = "https://yanhh3d.net/tien-nghich/tap-137"
    print(get_m3u8_with_selenium(url))