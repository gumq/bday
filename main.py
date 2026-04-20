from crawler.hh3d import get_movies
from db.database import get_last_episode, update_episode
from core.merger import build_list, total_duration
from core.encoder import encode
from services.notifier import send

def run():
    movies = get_movies()

    for m in movies:
        name = m["name"]
        current = m["current_episode"]

        last = get_last_episode(name)

        if current <= last:
            continue

        print("Processing:", name)

        # giả lập danh sách file đã tải
        files = [f"videos/{name}_{i}.mp4" for i in range(last+1, current+1)]

        selected = files[:6]  # demo

        duration = total_duration(selected)

        build_list(selected, "list.txt")

        success = encode("list.txt", f"{name}.mp4", duration)

        if success:
            update_episode(name, current)
            send(f"Done {name} tới tập {current}")
        else:
            send(f"Fail encode {name}")


if __name__ == "__main__":
    run()