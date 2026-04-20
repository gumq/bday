from utils.ffmpeg import get_duration

def build_list(files, list_path):
    with open(list_path, "w") as f:
        for file in files:
            f.write(f"file '{file}'\n")


def total_duration(files):
    return sum(get_duration(f) for f in files)