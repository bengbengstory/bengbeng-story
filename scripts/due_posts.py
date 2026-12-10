#!/usr/bin/env python3
"""讀 social/schedule.json，列出時間已到、還沒發的貼文；--mark 名稱 會把它標成已發。
排程格式：[{"post": "list01", "platforms": "instagram,facebook,threads", "at": "2026-12-16T20:30:00+08:00"}]"""
import json, sys, datetime
P = "social/schedule.json"
q = json.load(open(P))
now = datetime.datetime.now(datetime.timezone.utc)
if len(sys.argv) > 2 and sys.argv[1] == "--mark":
    for e in q:
        if e["post"] == sys.argv[2] and not e.get("done"):
            e["done"] = now.astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="minutes")
            try:
                h = json.load(open("social/posted.json"))
            except FileNotFoundError:
                h = []
            h.append({"post": e["post"], "platforms": e.get("platforms", "instagram,facebook,threads"), "at": e["done"]})
            json.dump(h, open("social/posted.json", "w"), ensure_ascii=False, indent=1); open("social/posted.json", "a").write("\n")
            break
    json.dump(q, open(P, "w"), ensure_ascii=False, indent=1); open(P, "a").write("\n")
else:
    for e in q:
        if not e.get("done") and datetime.datetime.fromisoformat(e["at"]) <= now:
            print(e["post"], e.get("platforms", "instagram,facebook,threads"))
