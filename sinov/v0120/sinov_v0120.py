"""Bilimjon 0.12.0 «v12» — u 09.12: «hammasi ha; Saboxatdan arab tili bo'yicha hamma narsani olib tashla; dizayn va qulayliklar».
 🕌 arab o'chiq bolada arab hech qayerda yo'q (arena, viktorina, ota hisoboti zanjiri, Ovozim, liga, ota menyusidagi «Arab so'zlari»)
 ⚡ 7 daqiqalik missiya · 🖼 missiya rasmi (har to'g'ri javob bo'lak bo'yaydi, oxirida galereyaga) · 🕌 TJ.5 qadamma-qadam (q1 tabiiy↔lozim, q2 muttasil↔munfasil)
 🧗 ota xulosasida dam olayotgan mavzular · ✨ tepa qator sarlavhasi kesilmaydi, «7 daqiqa» ikkinchi darajali tugma
Ishga tushirish: python3 sinov/v0120/sinov_v0120.py"""
import os, sys, time, subprocess, json, re
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(D, '..', '..'))
PORT = 8821; URL = f'http://localhost:{PORT}/'
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT)], cwd=SITE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
ERR = []; PE = []
def ok(c, m): print(('✅ ' if c else '❌ ') + m); (None if c else ERR.append(m))
html = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read(); VJ = json.load(open(os.path.join(SITE, 'version.json'), encoding='utf-8'))
VER = re.search(r"A\.VER = '([\d.]+)'", html)[1]; SWV = re.search(r"const V = P \+ '([\d.]+)'", open(os.path.join(SITE, 'sw.js'), encoding='utf-8').read())[1]
AR = re.compile(r'[؀-ۿ]')
try:
  with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    ctx.clock.install(time=__import__('datetime').datetime(2026, 12, 9, 17, 0))   # chorshanba
    P = ctx.new_page(); P.on('pageerror', lambda e: PE.append(str(e))); ev = P.evaluate
    P.goto(URL + '?tez=1'); P.wait_for_timeout(400)
    P.fill('#on', 'Sinov oila'); P.fill('#p1', '1234'); P.fill('#p2', '1234'); P.click('#go'); P.wait_for_timeout(300)
    SB, KC = ev("""(()=>{const A=BJ.A; const s=A.newBola({laqab:'Sabo',daraja:'g1',avatar:'🐼',dunyo:'orol'}), k=A.newBola({laqab:'Kichik',daraja:'g0',avatar:'🦁',dunyo:'garaj'}); k.arab='asosiy';
      [s,k].forEach(b=>{b.boshlandi=A.addDays(A.todayKey(),-20);}); A.S().sozlama.uyqu=''; A.S().joriy=s.id;
      ['AL.1','AL.2','AQ.1','TJ.1','M1.1','M1.2','H1.1','EN.salom'].forEach(id=>{const t=A.nodeSt(s,id); t.n=12; t.ok1=7; t.oyna=[1,0,1,1,0,1,1,1,1,0,1,1]; t.holat='mashq';});
      s.fanOff={ar:1}; A.save(true); return [s.id,k.id]})()""")
    X = lambda bid, e: ev(f"(()=>{{const A=BJ.A, b=A.S().bolalar['{bid}'], T=A.todayKey(); return {e}}})()")
    def GO(h, ms=500): ev("try{BJ.A.closeSheets()}catch(e){}; location.hash='x'"); P.wait_for_timeout(80); ev(f"location.hash='{h}'"); P.wait_for_timeout(ms)
    setj = lambda bid: ev(f"(()=>{{BJ.A.S().joriy='{bid}'; BJ.A.save(true)}})()")

    # ================= 0. VERSIYA =================
    yang = ev("BJ.A.YANGI")
    ok(VER == SWV == VJ['ver'] and tuple(map(int, VER.split('.'))) >= (0, 12, 0) and VJ['verk'] == ev("BJ.A.VERK"), f"Versiya: index {VER} = sw.js {SWV} = version.json {VJ['ver']} (v{VJ['verk']})")
    ok(VJ['yangi'] == yang and 2 <= len(yang) <= 4 and all(len(x) <= 90 for x in yang), f"version.json «yangi» = A.YANGI ({len(yang)} qator)")
    bd = html.split('function bolaDefaults()')[1][:1500]
    ok('misRasm' not in bd and 'tez:' not in bd, "Yangi maydonlar (b.misRasm, m.tez) bolaDefaults ga QO'SHILMAGAN")

    # ================= 1. 🕌 ARAB O'CHIQ — HECH QAYERDA YO'Q =================
    r = X(SB, "(()=>{const c={}; for(let i=0;i<300;i++){const p=A.arenaPick(b); const f=BJ.gen.reg[p.tugun].fan; c[f]=(c[f]||0)+1;} return c})()")
    ok('ar' not in r, f"Arena: 300 tanlovda arab yo'q ({r})")
    ok("kb.tugun[id].n > 0 && A.tugunOn(kb, id)" in html, "Oilaviy viktorina: bola savollari o'chiq fandan olinmaydi")
    r = X(SB, "[A.buildMission(b).steps.map(s=>s.fan).join(','), A.buildFinal(b).steps.map(s=>s.k).join(','), A.weekNodes(b).filter(id=>/^(A[LQYR]|TJ)/.test(id)).length]")
    ok('ar' not in r[0].split(',') and 'duel' not in r[1] and r[2] == 0, f"Missiya, yakshanba finali, hafta tugunlarida arab yo'q ({r[0]})")
    GO('ovozim', 600)
    ok(ev("!document.querySelector('[data-ovt=\"ar\"]') && !!document.querySelector('[data-ovt=\"uz\"]')"), "🎤 Ovozim: «🕌 Arabcha» tugmasi yo'q (o'zbekcha bor)")
    ev("BJ.A.otaOk={rol:'admin',t:Date.now()}; BJ.A.S().bolalar['" + KC + "'].fanOff={ar:1}; BJ.A.save(true)"); GO('ota', 700)
    ok(ev("!document.querySelector('[data-go=\"ota-arab\"]')"), "Ota menyusi: hamma bolada arab o'chiq — «🕌 Arab so'zlari» yo'q")
    ev("delete BJ.A.S().bolalar['" + KC + "'].fanOff; BJ.A.save(true)"); GO('ota', 700)
    ok(ev("!!document.querySelector('[data-go=\"ota-arab\"]')"), "Arab yoqiq bola bo'lsa — «🕌 Arab so'zlari» qaytadi")
    txt = ev("(()=>{const b=BJ.A.S().bolalar['" + SB + "']; return BJ.A.otaBolaHTML ? BJ.A.otaBolaHTML(b) : ''})()")
    src = html.split("const chains = (L === 'g0'")[1][:260]
    ok("A.fanOn(b, 'ar') ? ['al']" in src, "Ota hisoboti: arab alifbo zanjiri faqat arab yoqiq bolada")
    ok("x.arab === 'asosiy' && A.fanOn(x, 'ar')" in html, "Arab ligasi: arab o'chiq bola qatnashmaydi")
    for h in ['uy', 'missiya', 'mashq', 'daraxt', 'albom', 'estafeta', 'hikoya', 'viktorina', 'rassom', 'mantiq']:
      setj(SB); GO(h, 450); t = ev("document.body.innerText")
      if AR.search(t) or re.search(r'\barab', t, re.I): ok(False, f"#{h}: arab matni bor ({[l for l in t.split(chr(10)) if AR.search(l) or 'rab' in l][:2]})")
    ok(True, "10 ta bola ekranida arab harfi va «arab» so'zi yo'q")

    # ================= 2. ⚡ 7 DAQIQA =================
    r = X(SB, "(()=>{const n=A.buildMission(b), t=A.buildMission(b,{tez:1}), s=m=>m.steps.reduce((a,x)=>a+(x.k==='yakun'?0:(x.n||1)),0); return {n:s(n), t:s(t), tk:t.steps.map(x=>x.k).join(','), tez:t.tez, nk:n.steps.map(x=>x.k).join(',')}})()")
    ok(r['tez'] == 1 and not re.search(r'isinish|oqish|kashf|duel|qayta', r['tk']), f"Tez missiya: isinish/o'qish/kashfiyot/duel yo'q ({r['tk']})")
    X(SB, "(()=>{delete b.missiya; A.save(true)})()"); setj(SB); GO('uy', 700)   # yuqorida #missiya ochilgani uchun — bugungi missiya hali boshlanmagan holat
    ok(ev("!!document.querySelector('[data-tezm]')") and ev("document.documentElement.scrollWidth") <= 390, "Uyda «⚡ 7 daqiqa» tugmasi, 390 px da siljish yo'q")
    P.click('[data-tezm]'); P.wait_for_timeout(700)
    ok(X(SB, "!!(b.missiya && b.missiya.tez === 1 && b.missiya.sana === T)"), "«7 daqiqa» bosilsa — bugungi missiya tez rejimda boshlandi")
    ctx2 = br.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); ctx2.clock.install(time=__import__('datetime').datetime(2026, 12, 9, 17, 0))

    # ================= 3. 🖼 MISSIYA RASMI =================
    n0 = ev("(()=>{const e=document.querySelector('[data-mrb] i'); return e?e.textContent:''})()")
    ok(n0.startswith('0/'), f"Orol dunyosidagi bolada missiya rasmi belgisi ({n0})")
    ok(ev("!!document.querySelector('.top .ttl') && document.querySelector('.top .ttl').scrollWidth <= document.querySelector('.top .ttl').clientWidth + 1"), "Tepa qator: sarlavha kesilmagan (rasm bo'lsa pul belgisi yashirin)")
    for i in range(14):
      if ev("!!(window.__bjCur&&__bjCur()&&__bjCur().cb&&!(__bjCur().st&&__bjCur().st.fin))"): ev("window.__bjJavob(true)"); P.wait_for_timeout(350)
      else: ev("(()=>{const x=[...document.querySelectorAll('#app .btn')].find(e=>!e.disabled&&/➜|Davom|Keyingi|Boshla|tayyor|Tushundim/.test(e.innerText)); if(x) x.click()})()"); P.wait_for_timeout(350)
    n1 = ev("(()=>{const e=document.querySelector('[data-mrb] i'); return e?e.textContent:''})()")
    ok(n1 and int(n1.split('/')[0]) > 0, f"To'g'ri javoblardan keyin bo'yalgan bo'laklar oshdi ({n1})")
    r = X(SB, "(async()=>{ const m=b.missiya; m.mrSaqlandi=0; const x=await A.misRasm.tugadi(b, m); return [!!x, x&&x.tur, A.readLog(b.id,T).some(e=>e.t==='rassom'&&e.tur==='missiya'), await A.misRasm.tugadi(b, m)]})()")
    ok(r[0] and r[1] == 'missiya' and r[2] and r[3] is None, "Missiya tugaganda rasm galereyaga tushadi (bir marta, tur 'missiya')")
    r = X(KC, "[A.misRasm.on(b), (b.misRasm=true, A.misRasm.on(b)), (b.misRasm=false, A.misRasm.on(b))]")
    ok(r == [False, True, False], f"Garaj dunyosida standart o'chiq, ota-ona yoqadi/o'chiradi ({r})")
    ok('id="fmr"' in html and 'o0.misRasm' in html, "Ota-ona sozlamasida «🖼 Missiya rasmi» tanlovi")
    r = ev("(()=>{const M=BJ.A.misRasm.rasm({D:1}); const T=[]; return {n:M.R.length}})()")
    ok(r['n'] >= 8, f"Rasm bo'laklari yetarli ({r['n']})")

    # ================= 4. 🕌 TJ.5 qadamma-qadam =================
    r = ev("""(()=>{const G=BJ.gen, c={s:true}; const set=q=>{const a=new Set(); let bad=0, on=0; for(let i=0;i<120;i++){const it=G.make('TJ.5',q,{arTasdiq:{},tjTasdiq:{}}); if(G.valid(it)!==true) bad++; a.add(it.a); on=Math.max(on,it.o.length);} return {a:[...a].sort(), bad, on}}; return [set(1),set(2),set(3)]})()""")
    ok(r[0]['a'] == ['lozim', 'tabiiy'] and r[0]['on'] == 2 and r[0]['bad'] == 0, f"q1: faqat tabiiy ↔ lozim, 2 variant ({r[0]})")
    ok(r[1]['a'] == ['munfasil', 'muttasil'] and r[1]['on'] == 2 and r[1]['bad'] == 0, f"q2: faqat muttasil ↔ munfasil ({r[1]})")
    ok(r[2]['bad'] == 0 and r[2]['on'] >= 3, f"q3: to'rt tur (avvalgidek), yaroqli ({r[2]['on']} variant)")

    # ================= 5. 🧗 ota xulosasi =================
    X(SB, "(()=>{const t=A.nodeSt(b,'M1.2'); t.dam=A.addDays(T,2); A.save(true)})()")
    GO('ota', 700)
    ok(ev("(document.body.innerText.match(/🧗 Dam olyapti[^\\n]*/)||[''])[0].length > 15"), "Ota xulosasida «🧗 Dam olyapti …» (qaysi mavzu, qachondan qaytadi)")

    ok(not PE, f"Sahifa xatolari yo'q ({PE[:2]})")
    br.close()
finally:
  srv.terminate()
print(f"\n{'✅ HAMMASI O‘TDI' if not ERR else '❌ ' + str(len(ERR)) + ' ta xato'}"); sys.exit(1 if ERR else 0)
