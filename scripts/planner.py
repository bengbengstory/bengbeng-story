#!/usr/bin/env python3
"""發文排程台：在自己電腦開一個只有自己看得到的網頁（http://127.0.0.1:8770），
看有哪些貼文已備妥、拖到行事曆上排時間，按「儲存排程」就會更新 social/schedule.json 並推上 GitHub，
之後由「排程發文」流程在時間到時自動發出。"""
import datetime, glob, json, os, re, subprocess, sys, threading, webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8770
TW = datetime.timezone(datetime.timedelta(hours=8))
SKIP = {'schedule', 'posted', 'stats', 'hold'}
PLATFORMS = {'instagram', 'facebook', 'threads'}


LOCK = threading.Lock()


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, timeout=60)


def pull():
    with LOCK:
        return git('pull', '--rebase', '--autostash', '-q', 'origin', 'main')


def load(name, default):
    try:
        return json.load(open(os.path.join(ROOT, 'social', name + '.json')))
    except FileNotFoundError:
        return default


def local(url):
    return url.replace('https://bengbengstory.com', '') if url else ''


def scripts():
    """音檔/成品/EP*/EP*_故事大綱.md → 排程台上的「錄音稿」（音檔資料夾不進 git，只在這台電腦讀）"""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, '音檔', '成品', 'EP*', 'EP*_故事大綱.md'))):
        md = open(f, encoding='utf-8').read()
        title = next((l[2:].strip() for l in md.splitlines() if l.startswith('# ')), os.path.basename(f))
        m = re.search(r'預計上線：\s*(\d{1,2})/(\d{1,2})', md)
        date = ''
        if m:
            today = datetime.datetime.now(TW).date()
            mo, d = int(m.group(1)), int(m.group(2))
            y = today.year + (1 if mo < today.month - 6 else 0)
            date = f'{y}-{mo:02d}-{d:02d}'
        ep = os.path.basename(os.path.dirname(f)).split('_')[0]
        out.append({'ep': ep, 'title': title, 'date': date, 'md': md})
    return out


def state():
    posts = []
    for p in sorted(glob.glob(os.path.join(ROOT, 'social', '*.json'))):
        pid = os.path.basename(p)[:-5]
        if pid in SKIP:
            continue
        c = json.load(open(p))
        imgs = c.get('images') or ([c['image']] if c.get('image') else [])
        kind = 'video' if c.get('video') else ('carousel' if len(imgs) > 1 else 'image')
        posts.append({'id': pid, 'title': c.get('title', pid), 'category': c.get('category', 'other'), 'kind': kind,
                      'thumb': local(c.get('cover') or (imgs[0] if imgs else '')), 'images': [local(u) for u in imgs],
                      'video': local(c.get('video', '')), 'captions': {k: c.get(k, '') for k in ('instagram', 'facebook', 'threads')}})
    return {'posts': posts, 'scripts': scripts(), 'schedule': load('schedule', []), 'posted': load('posted', []), 'stats': load('stats', []), 'hold': load('hold', []), 'trial': {**TRIAL_INFO, 'list': trial_load()},
            'now': datetime.datetime.now(TW).isoformat(timespec='minutes')}


# ---- 徵求報名（個資只存在這台電腦的「音檔/徵求」資料夾，音檔/ 不進 git，絕不上傳）----
TRIAL_DIR = os.path.join(ROOT, '音檔', '徵求')
TRIAL_FILE = os.path.join(TRIAL_DIR, '報名資料.json')
TRIAL_INFO = {'deadline': '2026-12-27', 'slots': 3}
FIELDS = ['nick', 'age', 'likes', 'theme', 'detail', 'email', 'social']


def trial_load():
    try:
        return json.load(open(TRIAL_FILE, encoding='utf-8'))
    except FileNotFoundError:
        return []


def trial_save(lst):
    os.makedirs(TRIAL_DIR, exist_ok=True)
    json.dump(lst, open(TRIAL_FILE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def parse_mail(text):
    """把 FormSubmit 寄來的報名信（整封複製貼上）拆成欄位。"""
    keys = FIELDS + ['consent', '_subject', '_template', '_honey', '_autoresponse', 'Name', 'Value']
    pat = re.compile(r'^\s*(' + '|'.join(map(re.escape, keys)) + r')\s*[:：\t ]\s*(.*)$')
    out, cur = {}, None
    for line in text.splitlines():
        m = pat.match(line)
        if m:
            cur = m.group(1); out[cur] = m.group(2).strip(); continue
        if cur and line.strip():
            out[cur] = (out[cur] + '\n' + line.strip()).strip()
    return {k: out.get(k, '') for k in FIELDS}


def trial_action(body):
    lst = trial_load()
    act = body.get('act')
    now = datetime.datetime.now(TW)
    if act == 'add':
        a = parse_mail(body.get('text', ''))
        if not (a['nick'] or a['theme']):
            return False, '看不懂這封信，請把整封報名信（含 nick、theme 那幾行）複製貼上', lst
        if any(x.get('nick') == a['nick'] and x.get('email') == a['email'] for x in lst):
            return False, '這份報名已經加過了', lst
        a.update(id=now.strftime('%Y%m%d%H%M%S%f'), added=now.strftime('%m/%d'), status='new', note='')
        lst.append(a); trial_save(lst)
        return True, f"已加入 {a['nick'] or '一份報名'}", lst
    for x in lst:
        if x.get('id') == body.get('id'):
            if act == 'status' and body.get('status') in ('new', 'pick', 'wait', 'no'):
                x['status'] = body['status']
            elif act == 'note':
                x['note'] = str(body.get('note', ''))[:2000]
            elif act == 'delete':
                lst.remove(x)
            trial_save(lst)
            return True, '已更新', lst
    return False, '找不到這份報名', lst


def save(body):
    entries = body.get('schedule', []) if isinstance(body, dict) else body
    hold = body.get('hold', []) if isinstance(body, dict) else load('hold', [])
    ids = {p['id'] for p in state()['posts']}
    now = datetime.datetime.now(TW)
    clean = []
    for e in entries:
        if e.get('post') not in ids:
            return False, f"找不到貼文：{e.get('post')}"
        plats = [x for x in e.get('platforms', '').split(',') if x]
        if not plats or not set(plats) <= PLATFORMS:
            return False, f"{e['post']}：請至少勾一個平台"
        at = datetime.datetime.fromisoformat(e['at'])
        if at < now + datetime.timedelta(minutes=10):
            return False, f"{e['post']}：時間要在現在的 10 分鐘以後"
        clean.append({'post': e['post'], 'platforms': ','.join(plats), 'at': at.isoformat(timespec='minutes'), **({'auto': True} if e.get('auto') else {})})
    r = pull()
    if r.returncode:
        return False, '從 GitHub 更新失敗：' + r.stderr.strip()[-200:]
    done = [e for e in load('schedule', []) if e.get('done')]
    q = done + sorted(clean, key=lambda e: e['at'])
    path = os.path.join(ROOT, 'social', 'schedule.json')
    json.dump(q, open(path, 'w'), ensure_ascii=False, indent=1); open(path, 'a').write('\n')
    hp = os.path.join(ROOT, 'social', 'hold.json')
    json.dump(sorted(set(h for h in hold if h in ids)), open(hp, 'w'), ensure_ascii=False, indent=1); open(hp, 'a').write('\n')
    git('add', 'social/schedule.json', 'social/hold.json')
    if git('diff', '--cached', '--quiet').returncode == 0:
        return True, '排程沒有變動'
    summary = '、'.join(f"{e['post']} {e['at'][5:16].replace('T', ' ')}" for e in clean) or '清空'
    r = git('commit', '-q', '-m', f'更新發文排程：{summary}')
    if r.returncode:
        return False, '存檔失敗：' + r.stderr.strip()[-200:]
    r = git('push', '-q')
    if r.returncode:
        return False, '推上 GitHub 失敗：' + r.stderr.strip()[-200:]
    return True, f'已儲存並上傳 {len(clean)} 筆排程'


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def log_message(self, *a):
        pass

    def send_json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        if self.path in ('/', '/index.html'):
            self.send_response(302); self.send_header('Location', '/scripts/planner.html'); self.end_headers(); return
        if self.path == '/api/state':
            pull()
            return self.send_json(state())
        return super().do_GET()

    def do_POST(self):
        if self.path == '/api/trial' and self.headers.get('Origin') in (f'http://127.0.0.1:{PORT}', f'http://localhost:{PORT}'):
            ok, msg, lst = trial_action(json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or b'{}'))
            return self.send_json({'ok': ok, 'msg': msg, 'list': lst})
        if self.path != '/api/schedule' or self.headers.get('Origin') not in (f'http://127.0.0.1:{PORT}', f'http://localhost:{PORT}'):
            return self.send_json({'ok': False, 'msg': '不允許'}, 403)
        body = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or b'[]')
        ok, msg = save(body)
        self.send_json({'ok': ok, 'msg': msg, 'state': state()})


if __name__ == '__main__':
    srv = ThreadingHTTPServer(('127.0.0.1', PORT), H)
    url = f'http://127.0.0.1:{PORT}/'
    print('發文排程台已開啟：', url, '\n關掉這個視窗就會結束。')
    if '--no-open' not in sys.argv:
        threading.Timer(.6, lambda: webbrowser.open(url)).start()
    srv.serve_forever()
