import urllib.request

SOURCE_URL = "https://tv123.cc.cd/tv.m3u"
OUTPUT_FILE = "trans7.m3u"
TARGET_CH = "ch=2728"
TARGET_ID = 'tvg-id="2065"'
TARGET_NAME = "trans 7"
LOGO_URL = "https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/TRANS7_logo.svg/512px-TRANS7_logo.svg.png"

headers = {
    "User-Agent": "VLC/3.0.20 LibVLC/3.0.20",
    "Accept": "*/*",
}

req = urllib.request.Request(SOURCE_URL, headers=headers)
with urllib.request.urlopen(req, timeout=30) as resp:
    lines = resp.read().decode("utf-8", errors="ignore").splitlines()

matched_url = ""
channel_title = "Trans 7"

for i in range(len(lines) - 1):
    line = lines[i].strip()
    if not line.startswith("#EXTINF"):
        continue
    next_line = lines[i + 1].strip()
    if not next_line.startswith("http"):
        continue

    if (TARGET_CH in next_line) or (TARGET_ID in line) or (TARGET_NAME in line.lower()):
        matched_url = next_line
        if "," in line:
            title_part = line.rsplit(",", 1)[1].strip()
            if title_part:
                channel_title = title_part
        break

if not matched_url:
    raise RuntimeError("Channel Trans 7 tidak ditemukan di playlist sumber")

extinf = f'#EXTINF:-1 tvg-id="2065" tvg-name="Trans 7" tvg-logo="{LOGO_URL}" group-title="Indonesia",{channel_title}'
m3u_content = f"#EXTM3U\n{extinf}\n{matched_url}\n"

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(m3u_content)
