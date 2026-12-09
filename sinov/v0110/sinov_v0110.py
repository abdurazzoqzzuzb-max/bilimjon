"""Bilimjon 0.11.0 «v11» — u 09.12: «hamma bolalar tarixini yuklab, kim qayerda xato qilayotganini ko'rib, tuzat; beta emas — saytga».
Tahlil (4 bola, 3672 javob) topgani va shu sinov tekshiradigani:
 🐞 harf tugmali (yoz) savolda yakunlangan javob qayta yuborilardi (1 bolada 96 ta soxta xato) → onAnswer qulfi + tugmalar qulfi
 🧗 qiyinchilik tormozi: <45% mavzu 2 kun dam, q=1, oldingi qadam, qaytganda «📖 Avval eslab olaylik»; arena/arab/takror/xato-savol/fokus dam olayotganini bermaydi
 🎯 arena: «o'sish zonasi» ko'proq, eng yomon 5 ta emas · 🔍 «Farqini top»: farq boshqa turkumdan, chap katak — juftini ko'rsatadi
 ✋ diktant: tutuq belgisi darsi va katta «ʼ» tugmasi · 👑 admFan (admin «fan» buyrug'i) — bola fanini masofadan o'chirish
Ishga tushirish: python3 sinov/v0110/sinov_v0110.py"""
import os, sys, time, subprocess, json, re
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.abspath(os.path.join(D, '..', '..'))
PORT = 8819; URL = f'http://localhost:{PORT}/'
srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT)], cwd=SITE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
ERR = []; PE = []
def ok(c, m): print(('✅ ' if c else '❌ ') + m); (None if c else ERR.append(m))
html = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read(); VJ = json.load(open(os.path.join(SITE, 'version.json'), encoding='utf-8'))
VER = re.search(r"A\.VER = '([\d.]+)'", html)[1]; SWV = re.search(r"const V = P \+ '([\d.]+)'", open(os.path.join(SITE, 'sw.js'), encoding='utf-8').read())[1]
try:
  with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', device_scale_factor=1)
    ctx.clock.install(time=__import__('datetime').datetime(2026, 12, 9, 10, 0))   # chorshanba — oddiy missiya kuni
    P = ctx.new_page(); P.on('pageerror', lambda e: PE.append(str(e))); ev = P.evaluate
    P.goto(URL + '?tez=1'); P.wait_for_timeout(400)
    P.fill('#on', 'Sinov oila'); P.fill('#p1', '1234'); P.fill('#p2', '1234'); P.click('#go'); P.wait_for_timeout(300)
    K, S1 = ev("""(()=>{const A=BJ.A; const k=A.newBola({laqab:'Kichik',daraja:'g0',avatar:'🦁',dunyo:'garaj'}), s=A.newBola({laqab:'Sabo',daraja:'g1',avatar:'🐼',dunyo:'orol'});
      [k,s].forEach(b=>{b.boshlandi=A.addDays(A.todayKey(),-20);}); A.S().sozlama.uyqu=''; A.S().joriy=s.id; A.save(true); return [k.id,s.id]})()""")
    X = lambda bid, e: ev(f"(()=>{{const A=BJ.A, b=A.S().bolalar['{bid}'], T=A.todayKey(); return {e}}})()")
    T = ev("BJ.A.todayKey()")

    # ================= 0. VERSIYA =================
    yang = ev("BJ.A.YANGI")
    ok(VER == SWV == VJ['ver'] and tuple(map(int, VER.split('.'))) >= (0, 11, 0) and VJ['verk'] == ev("BJ.A.VERK"), f"Versiya: index {VER} = sw.js {SWV} = version.json {VJ['ver']} (v{VJ['verk']}) ≥ 0.11.0")
    ob = html.split('function obuna()')[1][:2500]
    ok(0 < ob.find('admFanOl(JSON.parse(x.j))') < ob.find('const rh = hsh(x.j)') and ob.count('admFanOl(') == 1, "👑 0.11.1: admFan mazmun hashi tekshiruvidan OLDIN qo'llanadi (eski telefon hujjatni qabul qilgan bo'lsa ham)")
    ok(VER == '0.11.0' or ev("BJ.A.yangilik.VER_YANGI[BJ.A.VER].join(',')").endswith('rassom,mantiq,sovga,avto'), "🆕 joriy versiya turi 0.11.0 ro'yxati bilan tugaydi (yangi bo'lim bo'lsa — oldida)")
    ok(VJ['yangi'] == yang and 2 <= len(yang) <= 4 and all(len(x) <= 90 for x in yang), f"version.json «yangi» = A.YANGI ({len(yang)} qator, ≤ 90 belgi)")
    ok(ev("BJ.A.yangilik.VER_YANGI['0.11.0'].join(',')") == 'rassom,mantiq,sovga,avto', "🆕 0.11.0 turi: hali kirilmagan 0.10.0 bo'limlari (🎨 rassom birinchi)")
    bd = html.split('function bolaDefaults()')[1][:1500]; dfl = html.split('function defaults()')[1][:1500]
    ok(not any(k in bd for k in ('dam:', 'eslat', 'tz:')) and 'admFan' not in dfl, "Yangi maydonlar (t.dam, t.eslat, b.tz, admFan) defaults/bolaDefaults ga QO'SHILMAGAN")
    ok("(?<" not in html.split('TORMOZ')[1][:6000], "Lookbehind regex yo'q (eski iOS)")

    # ================= 1. 🧗 TORMOZ — recordAnswer =================
    r = X(S1, """(()=>{const t=A.nodeSt(b,'M1.2'); b.fan.mat.cur='M1.2'; t.n=30; t.q=2; t.oyna=[0,1,0,0,1,0,0,0,1,0,0]; t.holat='qiyin'; b.takror.push({tugun:'M1.2',q:2,box:0,due:A.addDays(A.todayKey(),1)});
      const r=A.recordAnswer(b,{tugun:'M1.2',k:'x1'},{togri:0,togri_1:0,maslahat:1,javob_ms:9000,tur:'missiya'});
      const lg=A.readLog(b.id,A.todayKey()).filter(e=>e.t==='tormoz'); return {r, dam:t.dam, q:t.q, n:t.oyna.length, eslat:t.eslat, damda:A.damda(b,'M1.2'), tak:b.takror.some(x=>x.tugun==='M1.2'), lg:lg.length, acc:lg.length&&lg[0].acc, orqa:lg.length&&lg[0].orqa, izoh:(b.reja&&b.reja.izoh||[]).filter(x=>x.indexOf('🧗 M1.2')===0).length}})()""")
    ok(r['dam'] == ev(f"BJ.A.addDays('{T}',2)") and r['damda'] and r['q'] == 1 and r['n'] <= 5 and r['eslat'] == 1, f"12 tadan 3 to'g'ri (25%) → 2 kun dam ({r['dam']}), q=1, oyna {r['n']} ta, eslatma belgisi")
    ok(not r['tak'] and r['lg'] == 1 and 20 <= r['acc'] <= 35 and r['orqa'] == 'M1.1', f"Takrordan chiqarildi, log 'tormoz' (aniqlik {r['acc']}%, oldingi qadam {r['orqa']})")
    r = X(S1, """(()=>{const t=A.nodeSt(b,'M1.3'); t.n=8; t.oyna=[0,0,0,0,0,0,0,0]; A.recordAnswer(b,{tugun:'M1.3',k:'y'},{togri:0,togri_1:0,javob_ms:5000,tur:'missiya'}); const a=A.damda(b,'M1.3');
      const u=A.nodeSt(b,'M1.4'); u.n=20; u.oyna=[1,1,0,1,1,0,1,1,1,0,1]; A.recordAnswer(b,{tugun:'M1.4',k:'z'},{togri:0,togri_1:0,javob_ms:5000,tur:'missiya'}); return [a, A.damda(b,'M1.4')]})()""")
    ok(r == [False, False], "9 ta urinish (<10) yoki 67% aniqlik — tormoz YO'Q")
    r = X(S1, """(()=>{const t=A.nodeSt(b,'M1.2'); A.recordAnswer(b,{tugun:'M1.2',k:'x2'},{togri:0,togri_1:0,javob_ms:9000,tur:'missiya'}); return [t.oyna.length, A.readLog(b.id,A.todayKey()).filter(e=>e.t==='tormoz'&&e.tugun==='M1.2').length]})()""")
    ok(r[1] == 1, f"Dam paytidagi javob qayta tormoz qilmaydi (log {r[1]} ta)")

    # ================= 2. Tanlovlar dam olayotganini bermaydi =================
    r = X(S1, """(()=>{const c={}; for(let i=0;i<300;i++){const p=A.pickNode(b,'mat',{}); c[p.tugun]=(c[p.tugun]||0)+1;} return c})()""")
    ok('M1.2' not in r and r.get('M1.1', 0) > 100, f"pickNode: joriy M1.2 dam olsa — oldingi qadam M1.1 ({r.get('M1.1', 0)}/300), M1.2 umuman chiqmadi")
    r = X(S1, """(()=>{b.reja=b.reja||{}; b.reja.fokus={mat:['M1.2','M1.5']}; const c={}; for(let i=0;i<300;i++){const p=A.pickNode(b,'mat',{}); c[p.tugun]=(c[p.tugun]||0)+1;} return c})()""")
    ok('M1.2' not in r and r.get('M1.5', 0) > 0, "Fokus ro'yxatidagi dam olayotgan mavzu ham chiqmaydi (boshqasi chiqadi)")
    r = X(S1, """(()=>{const k=A.todayKey(); b.takror=[{tugun:'M1.2',q:1,box:0,due:k},{tugun:'M1.1',q:1,box:0,due:k}]; return A.dueReview(b).map(x=>x.tugun)})()""")
    ok(r == ['M1.1'], f"dueReview: dam olayotgan takrorga chiqmaydi ({r})")
    r = X(S1, """(()=>{['M0.4','M0.6','H1.1','EN.salom'].forEach((id,i)=>{const t=A.nodeSt(b,id); t.n=20; t.q=2; t.oyna=i===0?[0,0,1,0,0,0,0,0,1,0,0,0]:i===1?[1,1,0,1,0,1,1,0,1,1,1,0]:[1,1,1,1,1,1,1,1,1,1,1,1];});
      const c={}; for(let i=0;i<600;i++){const p=A.arenaPick?A.arenaPick(b):null; if(!p) return null; c[p.tugun]=(c[p.tugun]||0)+1; if(p.tugun==='M0.4'&&p.q!==1) c.qXato=1;} return c})()""")
    if r is None:
      r = X(S1, "null"); ok(False, "arenaPick A ga chiqarilmagan")
    else:
      ok('M1.2' not in r and r.get('M0.6', 0) > r.get('M0.4', 0) * 3 and not r.get('qXato'), f"Arena: o'sish zonasi (M0.6: {r.get('M0.6', 0)}) ≫ juda zaif (M0.4: {r.get('M0.4', 0)}, q=1), dam olayotgan M1.2 yo'q")
    r = X(S1, """(()=>{b.xq=[{id:'a',due:A.todayKey(),it:{tugun:'M1.2'}},{id:'b',due:A.todayKey(),it:{tugun:'M1.1'}}]; return A.xqDue(b).map(x=>x.id)})()""")
    ok(r == ['b'], f"Aynan xato savol (xq): dam olayotgan mavzuniki kutadi ({r})")

    # ================= 3. Dam tugagach — eslatma =================
    r = X(S1, """(()=>{const t=A.nodeSt(b,'M1.2'); t.dam=A.addDays(A.todayKey(),-0); const it1=A.makeItem(b,{tugun:'M1.2',q:1,tur:'missiya'}), it2=A.makeItem(b,{tugun:'M1.2',q:1,tur:'missiya'}); return [!!it1.eslat, !!it2.eslat, !!t.eslat, A.damda(b,'M1.2')]})()""")
    ok(r == [True, False, False, False], f"Dam tugadi (bugun = muddat) → 1-savolda eslatma, 2-sida yo'q ({r})")
    X(S1, "(()=>{const t=A.nodeSt(b,'M1.2'); t.eslat=1; A.save(true)})()")
    P.goto(URL + '?tez=1#sinov-M1.2-1'); P.wait_for_timeout(600)
    es = ev("(()=>{const e=document.querySelector('.eslat'); return e?e.innerText:''})()")
    ok('Avval eslab olaylik' in es and len(es) > 30, f"Ekranda «📖 Avval eslab olaylik» + qoida ({len(es)} belgi)")
    ok(ev("document.documentElement.scrollWidth") <= 390, "390 px: gorizontal siljish yo'q (eslatma bilan)")
    P.screenshot(path='/tmp/bj0110_eslat.png')

    # ================= 4. Bir martalik ko'chirish (b.tz) =================
    r = X(K, """(()=>{const t=A.nodeSt(b,'TJ.5'); t.n=40; t.oyna=[0,0,1,0,0,0,1,0,0,0,0,1]; const u=A.nodeSt(b,'M0.6'); u.n=20; u.oyna=[1,1,1,0,1,1,1,1,0,1,1,1]; delete b.tz;
      const n1=A.tormozKochir(b), n2=A.tormozKochir(b); return [n1,n2,b.tz,A.damda(b,'TJ.5'),A.damda(b,'M0.6')]})()""")
    ok(r == [1, 0, 1, True, False], f"tormozKochir: eski zaif (TJ.5 25%) darhol dam, kuchli tegilmaydi, ikkinchi marta ishlamaydi ({r})")
    r = X(K, """(()=>{const ids=['TJ.5','TJ.4']; const o=BJ.arab; return typeof A.arPick})()""")
    ok(r == 'function', "arPick mavjud (dam og'irligi 0 — kod tekshiruvi pastda)")
    ok("if (damda(b, id)) return 0;" in html and "if (!sum(w)) w = ids.map(() => 1);" in html, "arPick: dam olayotgan og'irligi 0, hammasi 0 bo'lsa — teng (bo'sh qolmaydi)")

    # ================= 5. 🐞 Harf tugmali savol — qayta yuborish yo'q =================
    P.goto(URL + '?tez=1#sinov-H2.6-1'); P.wait_for_timeout(700)
    n0 = X(S1, "A.readLog(b.id,A.todayKey()).filter(e=>e.t==='ans').length")
    def toldir_xato():
      ev("""(()=>{const it=window.__bjCur().it, T=BJ.uz.tok(it.a); const tiles=[...document.querySelectorAll('.tile')]; let j=0;
        T.forEach((h,i)=>{ let k=tiles.findIndex((t,x)=>!t.disabled && it.harflar[x]!==T[i]); if(k<0) k=tiles.findIndex(t=>!t.disabled); tiles[k].click(); });})()""")
      P.wait_for_timeout(120)
    # 1-urinish: hamma slotni noto'g'ri harf bilan
    toldir_xato(); P.click('[data-ok]'); P.wait_for_timeout(250)
    hint = ev("!!document.querySelector('#fb .hint')")
    ev("document.querySelectorAll('.slot.f').forEach(s=>s.click())"); P.wait_for_timeout(150)
    toldir_xato(); P.click('[data-ok]'); P.wait_for_timeout(400)
    n1 = X(S1, "A.readLog(b.id,A.todayKey()).filter(e=>e.t==='ans').length")
    dis = ev("(()=>{const b=document.querySelector('[data-ok]'); return !b || b.disabled})()")
    for _ in range(5): ev("(()=>{const b=document.querySelector('[data-ok]'); if(b) b.click(); const C=window.__bjCur(); if(C&&C.cb) C.cb({togri:false,javob:'x',xato_turi:'harf_adashdi'});})()")
    P.wait_for_timeout(300)
    n2 = X(S1, "A.readLog(b.id,A.todayKey()).filter(e=>e.t==='ans').length")
    ok(hint and n1 - n0 == 1, f"1-xato → maslahat, 2-xato → 1 ta yakuniy javob yozildi ({n1 - n0})")
    ok(dis and n2 == n1, f"Yakunlangach «Tekshir» qulf va 5 marta qayta bosish/yuborish yangi javob yozmadi ({n2 - n1})")
    ok(ev("(()=>{const t=[...document.querySelectorAll('.tile')]; return t.every(x=>x.disabled)})()"), "Harf tugmalari ham qulf (yoki kichik dars ekrani)")
    # Asl xato holati: egizak savolda 3-marta yiqilish → «Bu mavzu hozircha qiyin» + harf tugmalari ekranda qoladi
    def ikki_xato():
      toldir_xato(); P.click('[data-ok]'); P.wait_for_timeout(200); ev("document.querySelectorAll('.slot.f').forEach(s=>s.click())"); P.wait_for_timeout(100); toldir_xato(); P.click('[data-ok]'); P.wait_for_timeout(350)
    for _ in range(2):
      ev("(()=>{const b=document.querySelector('[data-twin]'); if(b){b.disabled=false; b.click();}})()"); P.wait_for_timeout(350); ikki_xato()
    qiyin = ev("(()=>{const f=document.querySelector('#fb .explain'); return f?f.innerText:''})()")
    m1 = X(S1, "A.readLog(b.id,A.todayKey()).filter(e=>e.t==='ans'||e.t==='dars').length")
    for _ in range(8): ev("(()=>{const b=document.querySelector('[data-ok]'); if(b) b.click();})()")
    P.wait_for_timeout(300); m2 = X(S1, "A.readLog(b.id,A.todayKey()).filter(e=>e.t==='ans'||e.t==='dars').length")
    ok('hozircha qiyin' in qiyin and m2 == m1 and ev("[...document.querySelectorAll('.tile,[data-ok]')].every(x=>x.disabled)"), f"3-yiqilishdan keyin «Tekshir»ni 8 marta bosish — yangi yozuv yo'q ({m2 - m1}), tugmalar qulf (avval 30–40 ta soxta xato yozilardi)")

    # ================= 6. ✋ Tutuq =================
    r = ev("""(()=>{const q=BJ.A.darsQadam({t:'yoz',a:"san'at",tugun:'H2.6'}); return q})()""")
    ok(r and 'tutuq' in r[0] and "sanʼat" in r[0] and len(r) <= 5, f"Diktant darsi: tutuq belgisi tushuntiriladi ({r[0][:60] if r else ''}…)")
    ok("tile${h === \"'\" ? ' tutuq' : ''}" in html, "RENDER.yoz: tutuq harfi tugmasiga «tutuq» klassi")
    P.goto(URL + '?tez=1&r=2#sinov-H2.6-1'); P.wait_for_timeout(500)
    ev("(()=>{const t=document.querySelector('.tiles'); if(t && !t.querySelector('.tutuq')) t.insertAdjacentHTML('beforeend','<button class=\"tile tutuq\">ʼ</button>')})()")
    fs_ = ev("(()=>{const t=document.querySelector('.tile.tutuq'), o=document.querySelector('.tile:not(.tutuq)'); return t&&o?[parseFloat(getComputedStyle(t).fontSize),parseFloat(getComputedStyle(o).fontSize)]:null})()")
    ok(fs_ and fs_[0] > fs_[1], f"«ʼ» tugmasi kattaroq ({fs_})")

    # ================= 7. 🔍 Farqini top =================
    r = ev("""(()=>{const G=BJ.gen; let bad=0, rang=0, ok=0; const col=['🔴','🔵','🟡','🟢','🟣','🟠'];
      for(let i=0;i<300;i++){const q=1+(i%3), it=G.make('L.4',q,{}); if(G.valid(it)!==true) bad++; if(it.A.concat(it.B).some(x=>col.includes(x))) rang++;
        if(q<3){ const setA=new Set(it.A); if(it.diff.every(d=>!setA.has(it.B[d]))) ok++; } }
      return {bad,rang,ok}})()""")
    ok(r['bad'] == 0 and r['rang'] == 0 and r['ok'] == 200, f"L.4: 300 ta yaroqli, rangli doira yo'q, q1–q2 da farq boshqa turkumdan ({r['ok']}/200)")
    P.goto(URL + '?tez=1#sinov-L.4-1'); P.wait_for_timeout(500)
    r = ev("""(()=>{const l=document.querySelector('[data-l="0"]'); l.click(); const p=document.querySelector('[data-r="0"]'); return [l.classList.contains('juft'), p.classList.contains('juft')]})()""")
    ok(r == [True, True], "Chap katakni bosish — o'ngdagi juftini ko'rsatadi (xato emas)")
    r = ev("""(()=>{const it=window.__bjCur().it, n=it.r*it.c; const yo=[...Array(n).keys()].filter(i=>!it.diff.includes(i)); document.querySelector(`[data-r="${yo[0]}"]`).click(); document.querySelector(`[data-r="${yo[1]}"]`).click(); return !!document.querySelector('.fc.blink')})()""")
    ok(r, "Kichik panjarada (2×3) 2 xatodan keyin maslahat (yonib-o'chadi)")

    # ================= 8. 👑 admFan =================
    r = X(S1, """(()=>{const ts=Date.now(); const n1=A.admFanOl({admFan:{[b.id]:{ar:1, fizika:1}, ts}}), off=!A.fanOn(b,'ar'), n2=A.admFanOl({admFan:{[b.id]:{ar:0}, ts}});
      const n3=A.admFanOl({admFan:{[b.id]:{ar:0}, ts:ts+1}}); return [n1, off, n2, n3, A.fanOn(b,'ar'), !!(b.fanOff&&b.fanOff.fizika)]})()""")
    ok(r == [1, True, 0, 1, True, False], f"admFanOl: ar o'chdi (noma'lum fan e'tiborsiz), o'sha ts qayta qo'llanmaydi, yangi ts — yoqildi ({r})")
    r = X(S1, """(()=>{A.admFanOl({admFan:{[b.id]:{ar:1}, ts:Date.now()+5}}); const m=A.buildMission(b); return m.steps.map(s=>s.fan)})()""")
    ok('ar' not in r, f"Arab o'chirilgach missiyada arab qadami yo'q ({','.join(r)})")

    ok(not PE, f"Sahifa xatolari yo'q ({PE[:2]})")
    br.close()
finally:
  srv.terminate()
print(f"\n{'✅ HAMMASI O‘TDI' if not ERR else '❌ ' + str(len(ERR)) + ' ta xato'}"); sys.exit(1 if ERR else 0)
