from config import MAX_SIZE
import os
import subprocess

def calc_bitrate(duration):
    raw = (MAX_SIZE * 8) / duration
    safe = raw * 0.75

    MIN = 1_500_000
    MAX = 2_200_000

    return int(max(MIN, min(safe, MAX)))


def encode(list_file, output, duration):

    bitrate = calc_bitrate(duration)

    for attempt in range(2):

        cmd = [
            "ffmpeg",
            "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", list_file,
            "-c:v", "h264_nvenc",
            "-preset", "p5",
            "-rc", "vbr",
            "-b:v", str(bitrate),
            "-maxrate", str(int(bitrate * 1.2)),
            "-bufsize", str(int(bitrate * 2)),
            "-c:a", "aac",
            "-b:a", "128k",
            output
        ]

        subprocess.run(cmd)

        if os.path.getsize(output) < MAX_SIZE:
            return True

        bitrate = int(bitrate * 0.85)

    return False