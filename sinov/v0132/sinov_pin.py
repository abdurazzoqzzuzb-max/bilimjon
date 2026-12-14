"""Bilimjon 0.13.2 — 🔑 PIN bulutdagi oila PIN'i bilan ham tekshiriladi (u, 14.12: «telefonda to'g'ri PIN xato beryapti — tuzat»).
Holat: telefon (B) oila holati bulutdan orqada — mahalliy PIN boshqa (oila kodi ham boshqa), o'z holatini bulutga yubora olmaydi (BLOK).
Kutilgan: bulutdagi to'g'ri PIN («boshqa qurilmada» → o'tkazish, ota-ona paneli, +10 daqiqa) o'tadi; noto'g'ri PIN — yo'q; mahalliy PIN ham ishlaydi;
bulutsiz (akkauntsiz) oilada eski xulq. Ishga tushirish: python3 sinov/v0132/sinov_pin.py"""

import os, sys, time, subprocess, json, threading
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(D, '..', '..')); FAKE = os.path.join(SITE, 'sinov', 'bulut')
PORT = 8832; URL = f'http://localhost:{PORT}/'
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT)], cwd=SITE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
ERR = []; PE = []
def ok(c, m): print(('✅ ' if c else '❌ ') + m); (None if c else ERR.append(m))
STORE = {}; LOCK = threading.RLock(); ADM = 'U_admintestuz'; BLOK = {'on': False}
def ruxsatli(uid): return uid == ADM or (STORE.get('ruxsat/' + str(uid)) or {}).get('holat') == 'ok'
def ruxsat(op, path, who):
    uid = who.get('uid'); p = path.split('/')
    if uid is None: return False
    if p[0] in ('ruxsat', 'ilova'): return op != 'list' or uid == ADM
    if p[0] == 'oila': return uid == ADM or (len(p) > 1 and uid == p[1] and (op in ('get', 'list') or ruxsatli(uid)))
    return p[0] == 'guruh'
def fs(arg):
    a = json.loads(arg); op = a[0]; who = a[-1] if isinstance(a[-1], dict) else {}; who = who or {}
    with LOCK:
        if not ruxsat(op if op != 'del' else 'del', a[1], who): return json.dumps({'__err': 'permission-denied'})
        if op == 'get': return json.dumps(STORE.get(a[1]))
        if op == 'list': pre = a[1] + '/'; return json.dumps([[k, v] for k, v in STORE.items() if k.startswith(pre) and '/' not in k[len(pre):]])
        if op == 'del': STORE.pop(a[1], None); return 'null'
        if op == 'set' and BLOK['on'] and a[1] == 'oila/U_dosttestuz': return json.dumps({'__err': 'permission-denied'})
        if op == 'set':
            path, data, merge = a[1], a[2], a[3]; old = dict(STORE.get(path) or {}) if merge else {}
            for k, v in data.items():
                if isinstance(v, dict) and '__au' in v: cur = list(old.get(k) or []); [cur.append(x) for x in v['__au'] if x not in cur]; old[k] = cur
                else: old[k] = v
            STORE[path] = old; return 'null'
    return 'null'
FILES = {'firebase-app.js': 'export function initializeApp(c){return {c}}', 'firebase-auth.js': open(os.path.join(FAKE, 'auth.js')).read(), 'firebase-firestore.js': open(os.path.join(FAKE, 'fs.js')).read()}
def tel(br, nom, ua=None):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', device_scale_factor=2, user_agent=ua); ctx.expose_function('__fs', fs)
    ctx.route('https://www.gstatic.com/firebasejs/**', lambda r: r.fulfill(status=200, content_type='text/javascript', body=FILES[r.request.url.split('/')[-1]]))
    pg = ctx.new_page(); pg.on('pageerror', lambda e: PE.append(f'{nom}: {e}')); return pg
IPH = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'
AND = 'Mozilla/5.0 (Linux; Android 14; SM-A546E) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36'
def kutf(pg, js, ms=10000):
    try: pg.wait_for_function(js, timeout=ms); return True
    except Exception: return False
Q = '?qulf=1'
try:
  with sync_playwright() as p:
    br = p.chromium.launch()
    STORE['ruxsat/U_dosttestuz'] = {'email': 'dost@test.uz', 'oila': 'Dost oila', 'ts': 1, 'holat': 'ok'}
    # ---- akkauntsiz oila: faqat mahalliy PIN
    L0 = tel(br, 'LOKAL', IPH); L0.goto(URL + Q); L0.wait_for_timeout(400)
    L0.fill('#on', 'Lokal'); L0.fill('#p1', '4321'); L0.fill('#p2', '4321'); L0.click('#go'); L0.wait_for_timeout(300)
    ok(L0.evaluate("BJ.A.pinTek('4321')") == 'admin' and L0.evaluate("BJ.A.pinTek('2468')") is None, "Akkauntsiz oila: mahalliy PIN o'tadi, boshqasi — yo'q")
    L0.context.close()
    # ---- Kompyuter (A): oila (PIN 2468) + bola + akkaunt
    PA = tel(br, 'A'); PA.goto(URL + Q); PA.wait_for_timeout(400)
    PA.fill('#on', 'Dost oila'); PA.fill('#p1', '2468'); PA.fill('#p2', '2468'); PA.click('#go'); PA.wait_for_timeout(300)
    bid = PA.evaluate("(()=>{const A=BJ.A; const b=A.newBola({laqab:'Lola',daraja:'g1',avatar:'🐼',dunyo:'orol'}); A.S().sozlama.uyqu=''; A.S().joriy=b.id; A.save(true); return b.id})()")
    PA.evaluate("BJ.A.otaOk={rol:'admin',t:Date.now()}"); PA.goto(URL + Q + '#ota-bulut'); PA.wait_for_timeout(500)
    PA.fill('#be', 'dost@test.uz'); PA.fill('#bp', 'parol123'); PA.click('[data-in]')
    ok(kutf(PA, "BJ.A.bulutUlangan && BJ.A.bulutUlangan()", 10000), "Kompyuter: akkaunt ulandi")
    PA.goto(URL + Q + '#mashq'); PA.wait_for_timeout(700)
    ok(PA.evaluate("BJ.A.bola().qurilma.nom") == 'Kompyuter', "Lola kompyuterga bog'landi")
    t0 = time.time(); yozildi = False
    while time.time() - t0 < 12:
        with LOCK:
            d = STORE.get(f'oila/U_dosttestuz/bolalar/{bid}'); o = STORE.get('oila/U_dosttestuz')
            if d and o and (json.loads(d['j']).get('qurilma') or {}).get('nom') == 'Kompyuter': yozildi = True; break
        PA.wait_for_timeout(300)
    ok(yozildi, "Oila va bola bulutga yozildi")
    # ---- Telefon (B): kiradi, keyin uning oila holati bulutdan orqada qoladi
    PB = tel(br, 'B', IPH); PB.goto(URL + Q + '#bulut'); PB.wait_for_timeout(600)
    if PB.locator('#be').count() == 0:
        PB.goto(URL + Q); PB.wait_for_timeout(400)
        if PB.locator('#bk').count(): PB.click('#bk'); PB.wait_for_timeout(500)
    PB.fill('#be', 'dost@test.uz'); PB.fill('#bp', 'parol123'); PB.click('[data-in]')
    ok(kutf(PB, f"BJ.A.S().bolalar && BJ.A.S().bolalar['{bid}'] && BJ.A.S().bolalar['{bid}'].qurilma", 15000), "Telefon: bola va uning qurilmasi (Kompyuter) bulutdan keldi")
    BLOK['on'] = True
    PB.evaluate("(()=>{const s=BJ.A.S(); s.oila=Object.assign({}, s.oila, {kod:'ESKIKD'}); s.pin=BJ.A.pinHash('5555'); BJ.A.save(true)})()")
    PB.evaluate(f"(()=>{{const s=BJ.A.S(); s.joriy='{bid}'; BJ.A.save(true)}})()"); PB.wait_for_timeout(1500)
    ok(PB.evaluate("BJ.A.pinRol('2468')") is None, "Telefonning mahalliy PIN'i bulutdagidan farq qiladi (xatoni takrorlash)")
    PB.goto(URL + Q + '#mashq'); PB.wait_for_timeout(500)
    ok(PB.locator('.qurq').count() == 1, "Telefon: «Lola boshqa qurilmada o'ynaydi»")
    PB.click('[data-qo]'); PB.wait_for_timeout(250)
    PB.fill('#qp', '1111'); PB.click('.sheet [data-ok]'); PB.wait_for_timeout(1200)
    ok(PB.locator('.sheet').count() == 1 and PB.evaluate(f"BJ.A.S().bolalar['{bid}'].qurilma.nom") == 'Kompyuter', "Noto'g'ri PIN (1111) — o'tkazilmadi")
    PB.fill('#qp', '2468'); PB.click('.sheet [data-ok]')
    ok(kutf(PB, f"BJ.A.S().bolalar['{bid}'].qurilma.nom==='iPhone'", 9000) and PB.locator('.qurq').count() == 0, "2468 (bulutdagi PIN) — Lola endi telefonda o'ynaydi")
    ok(PB.evaluate("BJ.A.S().pin") == PB.evaluate("BJ.A.pinHash('5555')"), "Telefon holati o'zgartirilmadi (faqat tekshirildi)")
    # ota-ona paneli tugmalari bilan 2468
    PB.evaluate("BJ.A.otaOk=null"); PB.goto(URL + Q + '#uy'); PB.wait_for_timeout(300); PB.goto(URL + Q + '#ota'); PB.wait_for_timeout(500)
    if PB.locator('[data-k="0"]').count():
        for d in '2468': PB.click(f'[data-k="{d}"]')
        ok(kutf(PB, "BJ.A.otaOk && BJ.A.otaOk.rol==='admin'", 9000), "Ota-ona paneli: 2468 bilan ochildi (admin)")
    else: ok(False, "Ota-ona PIN ekrani chiqmadi")
    PB.evaluate("BJ.A.otaOk=null"); PB.goto(URL + Q + '#uy'); PB.wait_for_timeout(300); PB.goto(URL + Q + '#ota'); PB.wait_for_timeout(500)
    for d in '5555': PB.click(f'[data-k="{d}"]')
    ok(kutf(PB, "BJ.A.otaOk && BJ.A.otaOk.rol==='admin'", 3000), "Ota-ona paneli: mahalliy PIN (5555) ham ishlaydi")
    PB.evaluate("BJ.A.otaOk=null"); PB.goto(URL + Q + '#uy'); PB.wait_for_timeout(300); PB.goto(URL + Q + '#ota'); PB.wait_for_timeout(500)
    for d in '1212': PB.click(f'[data-k="{d}"]')
    PB.wait_for_timeout(1500); ok(not PB.evaluate("BJ.A.otaOk") and PB.inner_text('#pd').strip() == '○ ○ ○ ○', "Ota-ona paneli: noto'g'ri PIN — yopiq, nuqtalar tozalandi")
    ok(PB.evaluate("document.documentElement.scrollWidth<=390"), "390 px — gorizontal siljish yo'q")
    ok(not PE, f"JS xato yo'q {PE[:3]}")
finally:
  srv.terminate()
print('\nJAMI XATO:', len(ERR)); [print(' -', e) for e in ERR]; sys.exit(1 if ERR else 0)
