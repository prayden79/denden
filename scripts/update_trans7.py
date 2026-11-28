import re
import urllib.request

SOURCE_URL = "https://tv123.cc.cd/tv.m3u"
OUTPUT_FILE = "trans7.m3u"
TVG_ID = "2065"

request = urllib.request.Request(
    SOURCE_URL,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=30) as response:
    playlist = response.read().decode(
        "utf-8", errors="replace"
    )

lines = playlist.splitlines()

channel_info = None
channel_url = None

for i, line in enumerate(lines):
    line = line.strip()

    if not line.startswith("#EXTINF:"):
        continue

    match = re.search(
        r'\btvg-id=["\']' + re.escape(TVG_ID) + r'["\']',
        line
    )

    if not match:
        continue

    channel_info = line

    for next_line in lines[i + 1:]:
        next_line = next_line.strip()

        if next_line.startswith("#EXTINF:"):
            break

        if next_line.startswith(("http://", "https://")):
            channel_url = next_line
            break

    if channel_url:
        break

if not channel_info or not channel_url:
    raise RuntimeError(
        "Channel tvg-id=2065 tidak ditemukan!"
    )

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.write("#EXTM3U\n")
    file.write(channel_info + "\n")
    file.write(channel_url + "\n")

print("Trans7 berhasil diperbarui!")
