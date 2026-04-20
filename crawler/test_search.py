from crawler.search import search_movie

movies = search_movie("luyện khí mười vạn năm")

for m in movies:
    print(m)