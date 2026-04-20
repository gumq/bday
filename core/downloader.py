import subprocess
import os

def download_m3u8(url, output):
    cmd = [
        "ffmpeg",
        "-y",
        "-i", url,
        "-c", "copy",
        output
    ]
    subprocess.run(cmd)
    return os.path.exists(output)