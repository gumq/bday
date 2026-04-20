import subprocess
import os
import sys

def download_episode(url, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)

    cmd = [
        sys.executable, "-m", "yt_dlp",
        "-f", "best[height<=720]",
        "-o", f"{output_dir}/%(title)s.%(ext)s",
        url
    ]

    subprocess.run(cmd)

    print("✅ Download xong")