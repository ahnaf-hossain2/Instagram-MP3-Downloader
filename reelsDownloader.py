
import os
import yt_dlp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "Downloads")
LINKS_FILE = os.path.join(BASE_DIR, "reels.txt")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

with open(LINKS_FILE, "r", encoding="utf-8") as file:
    links = file.readlines()

# Optional: use FFmpeg from PATH or a custom location
ffmpeg_location = os.environ.get("FFMPEG_LOCATION")

for index, url in enumerate(links, start=1):
    url = url.strip()

    if not url:
        continue

    print(f"\nProcessing Reel {index}/{len(links)}")

    options = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(
            DOWNLOAD_DIR, "%(title)s.%(ext)s"
        ),
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    if ffmpeg_location:
        options["ffmpeg_location"] = ffmpeg_location

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url])

    except Exception as error:
        print(f"Failed to process Reel {index}: {error}")

print("\nProcessing finished!")
