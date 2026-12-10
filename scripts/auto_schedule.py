#!/usr/bin/env python3
"""把 social/ 裡已備妥、還沒發也還沒排的貼文，自動排進每週節奏的下一個空時段（至少 20 小時後，讓人有時間看）。
social/hold.json 裡的貼文（在排程台按「移出排程」的）不會被自動排。有變動時印出 changed。"""
import datetime, glob, json, os
TW = datetime.timezone(datetime.timedelta(hours=8))
RHYTHM = {2: (['list'], '20:30'), 4: (['episode'], '20:30'), 5: (['reels'], '20:30'), 6: (['bts', 'resource', 'other'], '20:00')}  # 週一=0
ORDER = ['episode', 'list', 'reels', 'bts', 'resource', 'other']

def load(n, d):
    try: return json.load(open(f'social/{n}.json'))
    except FileNotFoundError: return d

sched, posted, hold = load('schedule', []), load('posted', []), set(load('hold', []))
taken = {e['post'] for e in sched} | {e['post'] for e in posted} | hold
posts = []
for p in sorted(glob.glob('social/*.json')):
    pid = os.path.basename(p)[:-5]
    if pid in ('schedule', 'posted', 'stats', 'hold') or pid in taken: continue
    c = json.load(open(p))
    posts.append((ORDER.index(c.get('category', 'other')) if c.get('category', 'other') in ORDER else 9, pid, c.get('category', 'other')))
now = datetime.datetime.now(TW)
used = {e['at'][:10] for e in sched if not e.get('done') or e['at'][:10] >= now.strftime('%Y-%m-%d')}
added = []
for _, pid, cat in sorted(posts):
    for i in range(0, 120):
        d = now + datetime.timedelta(days=i)
        r = RHYTHM.get(d.weekday())
        if not r or cat not in r[0] and not (cat not in sum((v[0] for v in RHYTHM.values()), []) and d.weekday() == 6): continue
        at = datetime.datetime.fromisoformat(f"{d:%Y-%m-%d}T{r[1]}:00+08:00")
        if at < now + datetime.timedelta(hours=20) or at.strftime('%Y-%m-%d') in used: continue
        used.add(at.strftime('%Y-%m-%d'))
        e = {'post': pid, 'platforms': 'instagram,facebook,threads', 'at': at.isoformat(timespec='minutes'), 'auto': True}
        sched.append(e); added.append(e); break
if added:
    sched.sort(key=lambda e: e['at'])
    json.dump(sched, open('social/schedule.json', 'w'), ensure_ascii=False, indent=1); open('social/schedule.json', 'a').write('\n')
    for e in added: print('changed', e['post'], e['at'])
