import subprocess
import os

def download_m3u8(m3u8_url, output_path):
    headers = "Referer: https://yanhh3d.net\r\nUser-Agent: Mozilla/5.0\r\n"

    cmd = [
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-headers", headers,
        "-i", m3u8_url,
        "-c", "copy",
        "-bsf:a", "aac_adtstoasc",
        output_path
    ]

    subprocess.run(cmd)

    if os.path.exists(output_path):
        print(f"✅ Download xong: {output_path}")
        return True
    else:
        print("❌ Download lỗi")
        return False