from crawler.search import search_movie

movies = search_movie("tiên nghịch")

print("Total:", len(movies))

for m in movies:
    print(m)