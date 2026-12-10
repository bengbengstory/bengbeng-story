#!/usr/bin/env python3
"""從 Firstory RSS ＋ YouTube 頻道 feed 產生 episodes.json（官網「故事列表」用）。
GitHub Actions 每 3 小時自動跑；手動：python3 scripts/update_episodes.py"""
import json, os, re, html, urllib.request
import xml.etree.ElementTree as ET

RSS = "https://feed.firstory.me/rss/user/cmxcf4khj03id01zm015w5dvi"
YT = "https://www.youtube.com/feeds/videos.xml?channel_id=UCdpYkmBWdz1KSVdCQm1oMAw"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bengbengstory-site"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def ep_no(title):
    m = re.search(r"EP\s*0*(\d+)", title, re.I)
    return int(m.group(1)) if m else None

def summary(desc):
    t = re.sub(r"<br\s*/?>", "\n", desc or "")
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    lines = [l.strip() for l in t.split("\n")]
    out = []
    for l in lines:
        if not l:
            if out: break
            continue
        out.append(l)
    return "".join(out)[:120]

ns = {"itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd",
      "atom": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}

videos = {}
try:
    for e in ET.fromstring(get(YT)).findall("atom:entry", ns):
        t = e.findtext("atom:title", "", ns)
        n = ep_no(t)
        if n and "#shorts" not in t.lower() and n not in videos:  # 只配對完整單集，不配 Shorts
            videos[n] = e.findtext("yt:videoId", "", ns)
except Exception as ex:
    print("YouTube feed 讀取失敗，略過：", ex)

eps = []
for it in ET.fromstring(get(RSS)).iter("item"):
    title = (it.findtext("title") or "").strip()
    n = ep_no(title)
    if not n: continue
    name = re.sub(r"^EP\s*\d+\s*[｜|]\s*", "", title)
    main, _, sub = name.partition("：")
    if not sub and "？" in name:
        i = name.index("？") + 1; main, sub = name[:i], name[i:]
    enc = it.find("enclosure")
    dur = int(it.findtext("itunes:duration", "0", ns) or 0)
    img = f"assets/episodes/ep{n:02d}.jpg"  # 官網專用圖優先，沒有就用貼文圖
    if not os.path.exists(os.path.join(ROOT, img)): img = f"social/ep{n:02d}.jpg"
    eps.append({
        "ep": n, "title": main, "subtitle": sub,
        "summary": summary(it.findtext("itunes:summary", "", ns) or it.findtext("description", "")),
        "date": it.findtext("pubDate", ""), "minutes": max(1, round(dur / 60)),
        "audio": enc.get("url") if enc is not None else "",
        "firstory": it.findtext("link", ""),
        "youtube": videos.get(n, ""),
        "image": img if os.path.exists(os.path.join(ROOT, img)) else "assets/cover-official.png",
    })
# 手動補充（例如「親子即興演出」標籤）：assets/episodes/extra.json，鍵是集數
xp = os.path.join(ROOT, "assets/episodes/extra.json")
extra = json.load(open(xp)) if os.path.exists(xp) else {}
for e in eps:
    e.update(extra.get(str(e["ep"]), {}))
eps.sort(key=lambda e: -e["ep"])
path = os.path.join(ROOT, "episodes.json")
new = json.dumps(eps, ensure_ascii=False, indent=1) + "\n"
old = open(path).read() if os.path.exists(path) else ""
if new != old:
    open(path, "w").write(new); print(f"已更新 {len(eps)} 集")
else:
    print("沒有變動")
