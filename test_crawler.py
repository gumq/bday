from crawler.hh3d import get_movies

movies = get_movies()

print("Total movies:", len(movies))

for m in movies[:5]:
    print(m)