from crawler.extract import get_best_m3u8

url = "https://yanhh3d.net/tien-nghich/tap-137"

m3u8 = get_best_m3u8(url)

print("FINAL:", m3u8)