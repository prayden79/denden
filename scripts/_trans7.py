import re
import urllib.request

SOURCE_URL = "https://tv123.cc.cd/tv.m3u"
OUTPUT_FILE = "trans7.m3u"
CHANNEL_ID = "2728"

request = urllib.request.Request(
    SOURCE_URL,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=30) as response:
    playlist = response.read().decode("utf-8", errors="replace")

channel_url = None

for line in playlist.splitlines():
    line = line.strip()

    if line.startswith("http") and re.search(
        r"[?&]ch=" + CHANNEL_ID + r"(?:&|$)", line
    ):
        channel_url = line
        break

if not channel_url:
    raise RuntimeError("Channel Trans7 ch=2728 tidak ditemukan.")

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.write("#EXTM3U\n")
    file.write("#EXTINF:-1,Trans7\n")
    file.write(channel_url + "\n")

print("Playlist Trans7 berhasil diperbarui.")
