"""Bilimjon 0.13.0 «v13» — u 09.12: ♟ Shaxmat qirolligi (TZ v1, 1-chiqarish: 1–2 bosqich + 🚲 velosiped yo'li), ota-ona rejimisiz;
🎒 maktabga tayyorlik (maktabgacha), 🏫 maktab haftasi (1–2-sinf), 👫 jamoa haftasi.
Ishga tushirish: python3 sinov/v0130/sinov_v0130.py"""
import os, sys, time, subprocess, json, re
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(D, '..', '..'))
PORT = 8822; URL = f'http://localhost:{PORT}/'
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT)], cwd=SITE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
ERR = []; PE = []
def ok(c, m): print(('✅ ' if c else '❌ ') + m); (None if c else ERR.append(m))
html = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read(); VJ = json.load(open(os.path.join(SITE, 'version.json'), encoding='utf-8'))
VER = re.search(r"A\.VER = '([\d.]+)'", html)[1]; SWV = re.search(r"const V = P \+ '([\d.]+)'", open(os.path.join(SITE, 'sw.js'), encoding='utf-8').read())[1]
try:
  with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    ctx.clock.install(time=__import__('datetime').datetime(2026, 12, 9, 17, 0))
    P = ctx.new_page(); P.on('pageerror', lambda e: PE.append(str(e))); ev = P.evaluate
    P.goto(URL + '?tez=1'); P.wait_for_timeout(400)
    P.fill('#on', 'Sinov oila'); P.fill('#p1', '1234'); P.fill('#p2', '1234'); P.click('#go'); P.wait_for_timeout(300)
    AB, OM = ev("""(()=>{const A=BJ.A; const a=A.newBola({laqab:'Kichik',daraja:'g0',avatar:'🦁',dunyo:'garaj'}), o=A.newBola({laqab:'Opa',daraja:'g2',avatar:'🦄',dunyo:'orol'});
      [a,o].forEach(b=>{b.boshlandi=A.addDays(A.todayKey(),-20); b.kun[A.addDays(A.todayKey(),-1)]={faol:600,fan:{},n:5,ok1:4,missiya:1};}); A.S().sozlama.uyqu=''; A.S().joriy=a.id; A.save(true); return [a.id,o.id]})()""")
    X = lambda bid, e: ev(f"(()=>{{const A=BJ.A, S=A.shax, b=A.S().bolalar['{bid}'], s=S.st(b), T=A.todayKey(); return {e}}})()")
    def GO(h, ms=500): ev("try{BJ.A.closeSheets()}catch(e){}; location.hash='x'"); P.wait_for_timeout(80); ev(f"location.hash='{h}'"); P.wait_for_timeout(ms)
    setj = lambda bid: ev(f"(()=>{{BJ.A.S().joriy='{bid}'; BJ.A.save(true)}})()")
    W = lambda: ev("document.documentElement.scrollWidth")

    # ================= 0. VERSIYA =================
    yang = ev("BJ.A.YANGI")
    ok(VER == SWV == VJ['ver'] and tuple(map(int, VER.split('.'))) >= (0, 13, 0) and VJ['verk'] == ev("BJ.A.VERK"), f"Versiya: index {VER} = sw.js {SWV} = version.json {VJ['ver']} (v{VJ['verk']})")
    ok(VJ['yangi'] == yang and 2 <= len(yang) <= 4 and all(len(x) <= 90 for x in yang), f"version.json «yangi» = A.YANGI ({len(yang)} qator)")
    bd = html.split('function bolaDefaults()')[1][:1500]
    ok('shx' not in bd and 'jm:' not in bd, "b.shx, b.jm bolaDefaults ga QO'SHILMAGAN")
    ok(ev("BJ.A.yangilik.VER_YANGI['0.13.0'][0]") == 'shaxmat' and ev("!!BJ.A.yangilik.B.shaxmat"), "🆕 Yangilik turi: ♟ Shaxmat qirolligi birinchi")
    ok(not re.search(r"\b(Dars|dars|test|Test)\b", ' '.join(ev("BJ.A.shax.matnlar()"))), "Ovoz matnlarida «dars», «test» so'zi yo'q (TZ: sarguzasht, missiya, darvoza)")

    # ================= 1. REJIM (ota-ona rejimisiz) =================
    r = [X(AB, "[S.rejim(b), S.limitN(b), S.veloMi(b)]"), X(OM, "[S.rejim(b), S.limitN(b), S.veloMi(b)]")]
    ok(r == [['kuch', 2, True], ['oddiy', 1, False]], f"Rejim o'zi: maktabgacha+garaj — kuch (2 missiya, velosiped), 2-sinf — oddiy (1) ({r})")

    # ================= 2. QOIDALAR va GENERATORLAR =================
    r = ev("""(()=>{const Y=BJ.A.shax.yurish; const R=Y('R',5,[2,2],{}).length, B=Y('B',5,[2,2],{}).length, Rb=Y('R',5,[0,0],{'2,0':{t:'P',q:false}}).map(m=>m.join()), Rc=Y('R',5,[0,0],{'2,0':{t:'P',q:true}}).filter(m=>m[2]).map(m=>m[0]+','+m[1]); return {R,B,Rb,Rc}})()""")
    ok(r['R'] == 8 and r['B'] == 8 and '1,0,false' in r['Rb'] and not any(x.startswith('2,0') or x.startswith('3,0') for x in r['Rb']) and r['Rc'] == ['2,0'], f"Rux/Fil yurishi: markazda 8 tadan; o'z donasi to'sadi, raqibni uradi, ortidan o'tmaydi")
    r = ev("""(()=>{const S=BJ.A.shax, G=S.GEN, b=BJ.A.bola(); let e=[]; const on=(t,a,c)=>t==='yol'?((a[0]===c[0])!==(a[1]===c[1])):(Math.abs(a[0]-c[0])===Math.abs(a[1]-c[1])&&a[0]!==c[0]);
      for(let i=0;i<200;i++){ for(const t of ['yol','qiya']){ const it=G[t](1+i%3); const yes=it.nomzod.filter(c=>on(t,c,it.bayroq)); if(yes.length!==1||yes[0].join()!==it.javob) e.push(t); }
        const y=G.yulduz(1+i%3, i%2?'R':'B'); if(y.t==='B' && y.yul.some(([x,yy])=>((x+yy)%2)!==((y.p[0]+y.p[1])%2))) e.push('fil-rang'); if(!y.yul.length) e.push('yulduz-bosh');
        const x=G.xavf(1+i%3); if(x.hit.join()!==S.yurish(x.t,x.n,x.p,x.dona).map(m=>m[0]+','+m[1]).join()) e.push('xavf');
        const o=G.ochkoz(1+i%3); if(Object.keys(o.dona).length<2) e.push('ochkoz');
        const g=G.rang(1+i%3); if(!['oq','qora'].includes(g.javob)) e.push('rang'); }
      return e.slice(0,5)})()""")
    ok(r == [], f"1000 ta topshiriq: to'g'ri/qiya yo'lda aynan 1 javob, Fil yulduzlari o'z rangida, xavf = qonuniy kataklar, ochko'z yechiladigan ({r})")
    ok(ev("(()=>{const f=BJ.A.shax.rangOf; return [f(0,3,4),f(3,0,4),f(1,3,4),f(0,7,8)].join()})()") == 'qora,qora,oq,qora', "Pastki chap va yuqori o'ng katak — qora (haqiqiy doskadagidek)")

    # ================= 3. 1-BOSQICH MISSIYASI (UI) =================
    setj(AB); GO('shaxmat', 700)
    ok(ev("!!document.querySelector('[data-velo]')") and W() <= 390, "Xarita: 🚲 velosiped tugmasi (kuch rejimi), 390 px da siljish yo'q")
    ok(ev("(()=>{const c=document.querySelectorAll('.shst'); return c.length===8 && c[0].classList.contains('cur') && [...c].slice(1).every(x=>x.classList.contains('qulf'))})()"), "8 bosqich: 1-ochiq, qolganlari qulf (1-bosqich tepada)")
    P.click('[data-mis="1"]'); P.wait_for_timeout(500)
    intro = 0
    while ev("!!document.querySelector('.shic [data-ok]')") and intro < 4: intro += 1; P.click('.shic [data-ok]'); P.wait_for_timeout(400)
    ok(intro == 2, f"1-bosqich oldidan 2 ta ovozli tanishtiruv (doska, yo'llar) — {intro}")
    for i in range(5):
      ok_ = ev("!!window.__shYech"); ev("window.__shYech()"); P.wait_for_timeout(350)
    P.wait_for_timeout(300)
    ok(ev("document.body.innerText.includes('Missiya tugadi')"), "5 topshiriq → «Missiya tugadi!»")
    r = X(AB, "[s.mis[1], s.kun[T], b.yulduz>0]")
    ok(r == [1, 1, True], f"Hisob: bosqich missiyasi 1, bugun 1, yulduz berildi ({r})")
    P.click('.shend [data-ok]'); P.wait_for_timeout(400)
    # ikkinchi missiya — keyin darvoza
    P.click('[data-mis="1"]'); P.wait_for_timeout(400)
    for i in range(5): ev("window.__shYech && window.__shYech()"); P.wait_for_timeout(300)
    P.click('.shend [data-ok]'); P.wait_for_timeout(400)
    ok(not ev("!!document.querySelector('[data-dar=\"1\"]')") and ev("document.body.innerText.includes('Sarguzasht kunlari 1/4')"), "2 missiya, lekin 1 kun — darvoza hali yo'q (1 bosqich ≈ 1 hafta)")
    X(AB, "(()=>{s.bk[1]=s.bk[1]||{}; for(let i=1;i<4;i++) s.bk[1][A.addDays(T,-i)]=1; A.save(true); return 1})()"); GO('shaxmat', 500)
    ok(ev("!!document.querySelector('[data-dar=\"1\"]')"), "≥2 missiya va 4 xil kun → «🏰 Darvoza» tugmasi")

    # ================= 4. DARVOZA va DETAL =================
    P.click('[data-dar="1"]'); P.wait_for_timeout(400)
    for i in range(5): ev("window.__shYech && window.__shYech()"); P.wait_for_timeout(300)
    r = X(AB, "[!!s.ot[1], s.bosq, s.kut.join(), s.detal.length]")
    ok(r[0] and r[1] == 2 and r[2] == '1' and r[3] == 0, f"Darvoza 5/5 → 1-bosqich o'tildi, 2-bosqich ochildi, detal 5 kun kutadi ({r})")
    r = X(AB, "(()=>{for(let i=1;i<5;i++) s.kun[A.addDays(T,-i)]=1; const n=S.detalTekshir(b); return [n, s.detal.join(), s.kut.length]})()")
    ok(r == [1, '1', 0], f"7 kunda 5 kun o'ynagach — 1-detal (rama) berildi ({r})")
    r = X(AB, "(()=>{s.mis[2]=2; s.bk[2]={}; for(let i=0;i<4;i++) s.bk[2][A.addDays(T,-i)]=1; return 1})()")
    P.click('.shend [data-ok]') if ev("!!document.querySelector('.shend [data-ok]')") else None; P.wait_for_timeout(300)
    # darvozadan o'tolmaslik
    X(AB, "(()=>{s.kun[T]=0; return 1})()"); GO('shaxmat', 500)
    P.click('[data-dar="2"]'); P.wait_for_timeout(400)
    for i in range(5):
      if i < 3: ev("window.__shYech && window.__shYech()")
      else:
        ev("(()=>{const t=[...document.querySelectorAll('.shk')]; const w=t.find(c=>!c.classList.contains('yor')&&!c.querySelector('.shd')&&!c.classList.contains('qiz')); for(let k=0;k<3;k++) w&&w.click(); window.__shYech && window.__shYech();})()")
      P.wait_for_timeout(350)
    r = X(AB, "[!!s.ot[2], s.bosq]")
    P.wait_for_timeout(400); tx = ev("document.body.innerText")
    ok(r == [False, 2] and 'Ertaga yana' in tx, f"Darvoza 3/5 → ochilmadi, hech narsa yo'qolmadi ({r}; {tx[:120]!r})")

    # ================= 5. NOQONUNIY YURISH va MASLAHAT =================
    setj(OM); GO('uy', 300)   # oddiy rejim: yorug'lik faqat 2 xatodan keyin
    X(OM, "(()=>{window.__r=null; S.topEkran(b,{tur:'yulduz',n:4,t:'R',p:[0,0],yul:[[3,0]],sav:'?',bosq:2},{sarlavha:'t',i:0,jami:1},r=>{window.__r=r}); return 1})()"); P.wait_for_timeout(300)
    at = lambda x, y: f"document.querySelector('.shk[data-k=\"{x},{y}\"]')"
    y0 = ev("document.querySelectorAll('.shk.yor').length")
    ev(at(1, 1) + ".click()"); ev(at(2, 2) + ".click()"); P.wait_for_timeout(200)
    r = [ev("!!" + at(0, 0) + ".querySelector('.shd')"), ev("!!document.querySelector('.shfb .hint')"), ev("document.querySelectorAll('.shk.yor').length")]
    ok(y0 == 0 and r[0] and r[1] and r[2] == 6, f"Noqonuniy katak (qiya): Rux qimirlamaydi; 2 xatodan keyin 6 ta qonuniy katak yorishadi + ovozli maslahat ({y0}, {r})")
    ev(at(3, 0) + ".click()"); P.wait_for_timeout(1500)
    ok(ev("window.__r && window.__r.ok && window.__r.xato===2"), "Yulduz terildi — natija: bajardi, 2 xato (ball olinmaydi, jazo yo'q)")
    setj(AB)

    # ================= 6. KUNLIK LIMIT =================
    r = X(AB, "(()=>{A.shLimitSinov=1; s.kun[T]=2; S.boshla(b,2,false); const t=document.body.innerText; document.querySelector('[data-yana]').click(); A.shLimitSinov=0; return [t.includes('Bugunga yetarli'), s.yana>=1]})()")
    ok(r == [True, True], f"Limit: «Bugunga yetarli, Shoh bobo ertaga kutadi! 👑», «Yana bittasi» qiziqish sifatida yoziladi ({r})")

    # ================= 7. 🚲 VELOSIPED, KATTALAR SAVOLI =================
    X(AB, "(()=>{s.detal=[1,2,3,4,5,6,7]; s.kut=[]; return 1})()"); GO('velosiped', 500)
    ok(not ev("!!document.querySelector('[data-imt]')") and W() <= 390, "7 detal: imtihon tugmasi yo'q")
    X(AB, "(()=>{s.detal=[1,2,3,4,5,6,7,8]; return 1})()"); GO('velosiped', 500)
    P.click('[data-imt]'); P.wait_for_timeout(300); P.fill('#kq', '1'); P.click('.scrim [data-ok]'); P.wait_for_timeout(200)
    ok(X(AB, "!s.imt"), "Kattalar savoliga noto'g'ri javob — imtihon tasdiqlanmadi")
    P.fill('#kq', str(ev("window.__kqJavob"))); P.click('.scrim [data-ok]'); P.wait_for_timeout(400)
    ok(X(AB, "s.imt===1") and ev("document.body.innerText.includes('Dadang sovg')") and not ev("document.body.innerText.includes('velosiped olishga')"), "To'g'ri javob → imtihon o'tdi, «Dadang sovg'ani tayyorlayapti 🎁» (hali «olishga» emas)")
    P.click('[data-sov]'); P.wait_for_timeout(300); P.fill('#kq', str(ev("window.__kqJavob"))); P.click('.scrim [data-ok]'); P.wait_for_timeout(400)
    ok(ev("document.body.innerText.includes('velosiped olishga')"), "«🎁 Sovg'a tayyor» (kattalar) → «Dadang bilan velosiped olishga!»")
    ok(not re.search(r"\d{2}\.\d{2}\.\d{4}", ev("document.body.innerText")), "Velosiped ekranida sana yo'q")
    setj(OM); GO('velosiped', 400)
    ok(ev("location.hash") == '#shaxmat' and not ev("!!document.querySelector('[data-velo]')"), "Oddiy rejimdagi bolada velosiped yo'li yo'q")

    # ================= 8. TANAFFUS =================
    r = X(AB, "[S.tanaffusMi(b,{oyinSoni:2}), S.tanaffusMi(b,{oyinSoni:1})]") + [X(OM, "S.tanaffusMi(b,{oyinSoni:2})")]
    ok(r == [True, False, False], f"Har 2-tanaffus — shaxmat (faqat kuch rejimi) ({r})")
    setj(AB); r = X(AB, "(()=>{window.__td=0; S.tanaffus(b, ()=>{window.__td=1}); return 1})()"); P.wait_for_timeout(300); ev("window.__shYech()"); P.wait_for_timeout(1500)
    ok(ev("window.__td") == 1, "Shaxmat tanaffusi tugagach missiyaga qaytadi")

    # ================= 9. UY: tayyorlik, maktab haftasi, jamoa =================
    setj(AB); GO('uy', 800)
    ok(ev("!!document.querySelector('[data-shgo]')") and ev("document.body.innerText.includes('Maktabga tayyorlik')") and ev("document.body.innerText.includes('Jamoa haftasi')"), "Kichikda: ♟ shaxmat, 🎒 maktabga tayyorlik, 👫 jamoa kartalari")
    ok(W() <= 390, "Uy ekrani 390 px")
    setj(OM); GO('uy', 800)
    r = X(OM, "A.uy13.maktabHafta(b)")
    ok(r and r['id'].startswith('M2.') and ev("document.body.innerText.includes('Maktab haftasi')"), f"2-sinfda «🏫 Maktab haftasi» — {r and r['nom']} ({r and r['w']}-hafta)")
    r = X(OM, "(()=>{const J=A.uy13.jamoa(b); A.bolalar().forEach(x=>A.weekDays(J.wk).forEach(k=>{x.kun[k]=Object.assign(x.kun[k]||{faol:60,fan:{},n:1,ok1:1},{missiya:1})})); const J2=A.uy13.jamoa(b), y0=b.yulduz, a=A.uy13.jamoaMukofot(b,J2), c=A.uy13.jamoaMukofot(b,J2); return [J.kerak, J2.bor>=J2.kerak, a, c, b.yulduz-y0]})()")
    ok(r[0] == 8 and r[1] and r[2] > 0 and r[3] == 0, f"Jamoa: 2 bola × 4 = 8 missiya; maqsadga yetgach +⭐ bir marta ({r})")
    r = ev("BJ.A.shax.M.sindarov")
    ok("o'n ikki yoshida" in r and '2025' in r and 'birinchi o\'zbek' in r, "Sindarov hikoyasi: 12 yoshida grossmeyster, 2025 Jahon kubogi, birinchi o'zbek g'olib (manba: FIDE, 26.11.2025)")
    ok("if (BJ.A.shax) BJ.A.shax.matnlar()" in open(os.path.join(SITE, 'sinov', 'ovoz', 'inventar.py'), encoding='utf-8').read(), "Ovoz inventari shaxmat matnlarini oladi (neyron mp3)")

    ok(not PE, f"Sahifa xatolari yo'q ({PE[:2]})")
    br.close()
finally:
  srv.terminate()
print(f"\n{'✅ HAMMASI O‘TDI' if not ERR else '❌ ' + str(len(ERR)) + ' ta xato'}"); sys.exit(1 if ERR else 0)
