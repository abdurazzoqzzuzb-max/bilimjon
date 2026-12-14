/* Bilimjon admin.js sinovi — soxta firebase-admin (auth, firestore, securityRules) bilan. Ishga tushirish: node sinov/admin/sinov_admin.js */
'use strict';
const path = require('path'), fs = require('fs'), os = require('os'), zlib = require('zlib');
const { ishla, haftaKunlari, kalitTop } = require(path.join(__dirname, '..', '..', 'admin', 'admin.js'));
let XATO = 0; const ok = (c, m) => { console.log((c ? '✅ ' : '❌ ') + m); if (!c) XATO++; };
// --- soxta ombor
const ST = {}, USERS = [];
const snap = (p, d) => ({ id: p.split('/').pop(), exists: d != null, data: () => d == null ? undefined : JSON.parse(JSON.stringify(d)) });
const db = {
  doc: p => ({ get: async () => snap(p, ST[p]), set: async (d, o) => { ST[p] = o && o.merge ? Object.assign({}, ST[p] || {}, d) : Object.assign({}, d); }, delete: async () => { delete ST[p]; } }),
  collection: p => ({ get: async () => { const pre = p + '/', docs = Object.keys(ST).filter(k => k.startsWith(pre) && !k.slice(pre.length).includes('/')).map(k => snap(k, ST[k])); return { docs, size: docs.length, forEach: f => docs.forEach(f) }; } })
};
const user = (uid, email, x) => Object.assign({ uid, email, disabled: false, customClaims: null, metadata: { creationTime: 'Thu, 05 Nov 2026 10:00:00 GMT', lastSignInTime: 'Sat, 07 Nov 2026 18:00:00 GMT' } }, x || {});
const auth = {
  listUsers: async (n, t) => t ? { users: USERS.slice(2) } : { users: USERS.slice(0, 2), pageToken: USERS.length > 2 ? 'p2' : undefined },
  getUserByEmail: async e => { const u = USERS.find(x => x.email === e); if (!u) throw new Error('yo\'q'); return u; },
  updateUser: async (uid, d) => { const u = USERS.find(x => x.uid === uid); if (d.password) u._parol = d.password; if ('disabled' in d) u.disabled = d.disabled; },
  setCustomUserClaims: async (uid, c) => { USERS.find(x => x.uid === uid).customClaims = c; },
  deleteUser: async uid => { USERS.splice(USERS.findIndex(x => x.uid === uid), 1); }
};
let QOYILDI = null; const rules = { releaseFirestoreRulesetFromSource: async s => { QOYILDI = s; } };
// --- ma'lumot
USERS.push(user('UadminUID', 'admin@test.uz'), user('UjavUID', 'dost@test.uz'), user('Ujav2UID', 'dost2@test.uz'));
const bu = haftaKunlari(0), otgan = haftaKunlari(1);
const bola = (id, laqab, d) => ({ id, laqab, avatar: '🌸', daraja: 'g1', kun: d });
ST['oila/UadminUID'] = { j: JSON.stringify({ oila: { nom: 'Admin oila' }, tartib: ['a1'] }), ts: Date.now(), v: '0.7.5', e: 'admin@test.uz' };
ST['oila/UadminUID/bolalar/a1'] = { j: JSON.stringify(bola('a1', 'Ali', { [bu[0]]: { faol: 1800, n: 30, ok1: 27, missiya: 1 } })) };
ST['oila/UjavUID'] = { j: JSON.stringify({ oila: { nom: 'Dost oila' }, tartib: ['s1'] }), ts: Date.now() - 3600e3, v: '0.7.4' };
ST['oila/UjavUID/bolalar/s1'] = { j: JSON.stringify(bola('s1', 'Sabo', { [bu[1]]: { faol: 1500, n: 20, ok1: 17, missiya: 1 }, [otgan[2]]: { faol: 900, n: 10, ok1: 6 } })) };
ST['oila/UjavUID/log/s1_' + bu[1]] = { bid: 's1', kun: bu[1], e: ['{"t":"ans"}'] };
ST['ruxsat/UjavUID'] = { email: 'dost@test.uz', oila: 'Dost oila', ts: 1, holat: 'ok' };
ST['guruh/ABCDEFGH23'] = { yaratdi: 'UadminUID', ts: 1 }; ST['guruh/ABCDEFGH23/oilalar/UadminUID'] = { ts: 1 };
const L = []; const log = s => L.push(String(s)); const run = (b, x) => ishla(b, Object.assign({ auth, db, rules, log, A1: '', A2: '', TASDIQ: '' }, x || {}));
const xato = async (b, x) => { try { await run(b, x); return null; } catch (e) { return e.message; } };
(async () => {
  L.length = 0; await run('holat'); const h = L.join('\n');
  ok(/akkauntlar: 3 ta/.test(h) && h.includes('dost2@test.uz') && h.includes('«Dost oila»') && h.includes('Sabo') && h.includes('v0.7.4'), 'holat: 3 akkaunt (2 sahifa), oila, bola, versiya');
  ok(h.includes('ruxsat: ruxsat bor') && h.includes("ruxsat: so'ralmagan") && h.includes("bulutda ma'lumot yo'q"), 'holat: ruxsat holatlari va bulutsiz akkaunt');
  L.length = 0; await run('statistika', { A1: 'dost@test.uz' }); const s = L.join('\n');
  ok(s.includes("bu hafta   : 1 kun · 25 daq · 1 missiya · 85% to'g'ri (20)") && s.includes("1 hafta oldin: 1 kun · 15 daq · 0 missiya · 60% to'g'ri (10)"), 'statistika: bu hafta va o\'tgan hafta');
  L.length = 0; await run('statistika', { A1: 'hammasi' }); ok(L.join('\n').includes('Ali') && L.join('\n').includes('Sabo'), 'statistika hammasi: ikkala oila');
  await run('ruxsat', { A1: 'dost2@test.uz', A2: 'ok' });
  ok(ST['ruxsat/Ujav2UID'] && ST['ruxsat/Ujav2UID'].holat === 'ok' && ST['ruxsat/Ujav2UID'].email === 'dost2@test.uz', "ruxsat: so'rovsiz akkauntga ham ruxsat (yozuv yaratiladi)");
  await run('ruxsat', { A1: 'dost@test.uz', A2: 'blok' }); ok(ST['ruxsat/UjavUID'].holat === 'blok' && ST['ruxsat/UjavUID'].oila === 'Dost oila', "ruxsat blok: eski maydonlar saqlanadi");
  ok(/ok \| rad/.test(await xato('ruxsat', { A1: 'dost@test.uz', A2: 'zo\'r' }) || ''), 'ruxsat: noto\'g\'ri holat rad');
  await run('admin', { A1: 'dost2@test.uz', A2: 'ber' }); ok(USERS.find(u => u.uid === 'Ujav2UID').customClaims.admin === true, 'admin ber: custom claim');
  await run('admin', { A1: 'dost2@test.uz', A2: 'ol' }); ok(!('admin' in USERS.find(u => u.uid === 'Ujav2UID').customClaims), 'admin ol');
  ok(/6 belgi/.test(await xato('parol', { A1: 'dost@test.uz', A2: '123' }) || ''), 'parol: 6 belgidan kam — rad');
  L.length = 0; await run('parol', { A1: 'dost@test.uz', A2: 'yangiParol7' });
  ok(USERS.find(u => u.uid === 'UjavUID')._parol === 'yangiParol7' && !L.join('').includes('yangiParol7'), 'parol o\'rnatildi va logga yozilmadi');
  ok(/yo'q/.test(await xato('parol', { A1: 'yoq@test.uz', A2: '123456' }) || ''), "parol: yo'q email — tushunarli xato");
  await run('akkaunt', { A1: 'dost@test.uz', A2: 'ochir' }); ok(USERS.find(u => u.uid === 'UjavUID').disabled, "akkaunt ochir: o'chirib qo'yildi");
  await run('akkaunt', { A1: 'dost@test.uz', A2: 'yoq' }); ok(!USERS.find(u => u.uid === 'UjavUID').disabled, 'akkaunt yoq');
  ok(/TASDIQ=HA/.test(await xato('kochir', { A1: 'dost@test.uz', A2: 'dost2@test.uz' }) || ''), "kochir: tasdiqsiz — rad");
  await run('kochir', { A1: 'dost@test.uz', A2: 'dost2@test.uz', TASDIQ: 'HA' });
  ok(ST['oila/Ujav2UID'] && ST['oila/Ujav2UID/bolalar/s1'] && ST['oila/Ujav2UID/log/s1_' + bu[1]] && ST['oila/UjavUID/bolalar/s1'], "kochir: oila + bola + log yangi akkauntda, eskisi qoldi");
  ok(/TASDIQ=HA/.test(await xato('akkaunt', { A1: 'dost@test.uz', A2: 'ochirish' }) || ''), "akkaunt ochirish: tasdiqsiz — rad");
  const qd = fs.mkdtempSync(path.join(os.tmpdir(), 'bjq')); const R0 = path.join(__dirname, '..', '..'), QF = [path.join(R0, 'firestore.rules'), path.join(R0, 'beta', 'firestore.rules')]   // eng yangi (claim bor) qoidalar
    .find(f => fs.existsSync(f) && fs.readFileSync(f, 'utf8').includes('token.admin')) || path.join(R0, 'firestore.rules');
  fs.copyFileSync(QF, path.join(qd, 'firestore.rules'));
  await run('qoidalar', { A1: 'admin@test.uz', QOIDA_FAYL: path.join(qd, 'firestore.rules') });
  fs.mkdirSync(path.join(qd, 'beta')); fs.writeFileSync(path.join(qd, 'beta', 'firestore.rules'), "// beta __ADMIN_UID__ token.admin");
  await run('qoidalar', { A1: 'admin@test.uz', QOIDA_FAYL: path.join(qd, 'firestore.rules') });
  ok(QOYILDI === "// beta UadminUID token.admin", 'qoidalar: beta/firestore.rules bo\'lsa — o\'sha (eng yangi) qo\'yiladi');
  await run('qoidalar', { A1: 'admin@test.uz', QOIDA_FAYL: path.join(__dirname, '..', '..', 'firestore.rules') }).catch(() => {});
  fs.rmSync(path.join(qd, 'beta'), { recursive: true }); await run('qoidalar', { A1: 'admin@test.uz', QOIDA_FAYL: path.join(qd, 'firestore.rules') });
  ok(QOYILDI && QOYILDI.includes("'UadminUID'") && !QOYILDI.includes('__ADMIN_UID__') && QOYILDI.includes('request.auth.token.admin == true'), "qoidalar: admin uid qo'yildi, claim ham qoldi");
  // qoidalar ogohlantirishi: bulutda oilasi bor, ruxsati yo'q (dost — blok) akkauntlar ro'yxati
  L.length = 0; await run('qoidalar', { A1: 'admin@test.uz', QOIDA_FAYL: path.join(qd, 'firestore.rules') }); const qw = L.join('\n');
  ok(/Ruxsatsiz 1 ta oila/.test(qw) && qw.includes('dost@test.uz') && !qw.includes('dost2@test.uz'), "qoidalar: ruxsatsiz oilalar haqida ogohlantirish (admin va ruxsatlilar yo'q)");
  // ruxsat hammasi ok: admin oilasiga ok, blok qilingan dost o'zgarmaydi
  L.length = 0; await run('ruxsat', { A1: 'hammasi', A2: 'ok' });
  ok(ST['ruxsat/UadminUID'] && ST['ruxsat/UadminUID'].holat === 'ok' && ST['ruxsat/UadminUID'].oila === 'Admin oila' && ST['ruxsat/UjavUID'].holat === 'blok' && /Ruxsat berildi: 1 ta oila · o'zgarmadi: 2 ta/.test(L.join('\n')), "ruxsat hammasi ok: bulutdagi oilalarga ruxsat, blok/ok o'zgarmaydi");
  ok(/hammasi ok/.test(await xato('ruxsat', { A1: 'hammasi', A2: 'rad' }) || ''), 'ruxsat hammasi: faqat ok');
  // kalitTop: secret → SA_FAYL → yopiq repodagi istalgan nomli JSON (ildiz yoki kalit/)
  const SA = JSON.stringify({ type: 'service_account', project_id: 'bilimjon-4c008', private_key: '-----BEGIN PRIVATE KEY-----\nX\n-----END PRIVATE KEY-----\n', client_email: 'firebase-adminsdk-x@bilimjon-4c008.iam.gserviceaccount.com' });
  const kd = fs.mkdtempSync(path.join(os.tmpdir(), 'bjk'));
  ok(kalitTop({}, kd) === null, "kalitTop: kalit yo'q — null");
  fs.writeFileSync(path.join(kd, 'package.json'), '{"name":"x"}'); fs.writeFileSync(path.join(kd, 'README.md'), '# x');
  ok(kalitTop({}, kd) === null, "kalitTop: boshqa JSON fayl kalit deb olinmaydi");
  fs.mkdirSync(path.join(kd, 'kalit')); fs.writeFileSync(path.join(kd, 'kalit', 'abc.json'), SA);
  ok((kalitTop({}, kd) || {}).manba === 'fayl', 'kalitTop: kalit/ papkasidagi fayl topiladi');
  fs.rmSync(path.join(kd, 'kalit'), { recursive: true }); fs.writeFileSync(path.join(kd, 'bilimjon-4c008-firebase-adminsdk-fbsvc-1a2b3c4d5e.json'), SA);
  const k1 = kalitTop({ FIREBASE_SA: '', SA_FAYL: path.join(kd, 'kalit', 'sa.json') }, kd);
  ok(k1 && k1.manba === 'fayl' && JSON.parse(k1.sa).project_id === 'bilimjon-4c008', "kalitTop: telefondan yuklangan (Firebase bergan nomli) fayl ildizda topiladi, bo'sh secret e'tiborsiz");
  ok((kalitTop({ FIREBASE_SA: SA }, kd) || {}).manba === 'secret', 'kalitTop: secret bo\'lsa — secret ustun');
  // asosiy blok (admin.js to'g'ridan-to'g'ri): soxta firebase-admin moduli, kalit — yopiq repo papkasidan
  const nm = fs.mkdtempSync(path.join(os.tmpdir(), 'bjm')); fs.mkdirSync(path.join(nm, 'firebase-admin'));
  fs.writeFileSync(path.join(nm, 'firebase-admin', 'index.js'), "let P=null;module.exports={credential:{cert:c=>{if(!c.private_key)throw new Error('kalit buzuq');return c;}},initializeApp:o=>{P=o.projectId;},auth:()=>({}),firestore:()=>({}),securityRules:()=>({})};");
  const cp = require('child_process'), A = path.join(__dirname, '..', '..', 'admin', 'admin.js');
  const r1 = cp.spawnSync('node', [A], { env: Object.assign({}, process.env, { NODE_PATH: nm, BUYRUQ: 'yordam', SA_PAPKA: kd, FIREBASE_SA: '' }), encoding: 'utf8' });
  ok(r1.status === 0 && r1.stdout.includes('yopiq repodagi fayl') && r1.stdout.includes('bilimjon-4c008') && !r1.stdout.includes('PRIVATE KEY'), "admin.js: yuklangan fayl bilan ishga tushadi, kalit logga chiqmaydi");
  const r2 = cp.spawnSync('node', [A], { env: Object.assign({}, process.env, { NODE_PATH: nm, BUYRUQ: 'yordam', SA_PAPKA: nm, FIREBASE_SA: '' }), encoding: 'utf8' });
  ok(r2.status === 1 && r2.stderr.includes("Kalit yo'q"), "admin.js: kalitsiz — tushunarli xato");
  // orqaga: qoidalar - eski → qoidalar/firestore-0.5.0.rules (o'zgarishsiz)
  fs.mkdirSync(path.join(qd, 'qoidalar')); fs.writeFileSync(path.join(qd, 'qoidalar', 'firestore-0.5.0.rules'), '// eski 0.5.0');
  L.length = 0; await run('qoidalar', { A1: '-', A2: 'eski', QOIDA_FAYL: path.join(qd, 'firestore.rules') });
  ok(QOYILDI === '// eski 0.5.0' && /Eski \(0\.5\.0\)/.test(L.join('')), "qoidalar eski: 0.5.0 qoidalariga qaytish (email kerak emas)");
  ok(fs.existsSync(path.join(R0, 'qoidalar', 'firestore-0.5.0.rules')), 'repoda qoidalar/firestore-0.5.0.rules bor');
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'bjz')); L.length = 0; const f = await run('zaxira', { ZAXIRA_PAPKA: tmp });
  const z = JSON.parse(zlib.gunzipSync(fs.readFileSync(f)));
  ok(Object.keys(z.oila).length === 3 && z.oila.UjavUID.bolalar.s1 && Object.keys(z.oila.UjavUID.log).length === 1 && z.ruxsat.UjavUID && z.guruh.ABCDEFGH23.oilalar.UadminUID, 'zaxira: oila (bola, log), ruxsat, guruh — hammasi faylda');
  // 📈 tahlil: hamma oila → gzip+base64 logda, rasm satrlari qisqartiriladi
  ST['oila/UadminUID'].j = JSON.stringify({ oila: { nom: 'Admin oila' }, tartib: ['a1'], sovga: [{ rasm: 'data:image/jpeg;base64,' + 'A'.repeat(5000) }] });
  L.length = 0; await run('tahlil', { A1: '30' });
  const tb = L.slice(L.indexOf('=== TAHLIL-B64 BOSHI ===') + 1, L.indexOf('=== TAHLIL-B64 OXIRI ===')).join(''), tz = JSON.parse(zlib.gunzipSync(Buffer.from(tb, 'base64')));
  const ta = tz.oila.find(o => o.email === 'admin@test.uz'), tj = tz.oila.find(o => o.email === 'dost@test.uz');
  if (process.env.DBG) console.log(tz.oila.length, ta && ta.j.sovga, tj && Object.keys(tj.log), Math.max(...L.map(s => s.length)));
  ok(tz.kun === 30 && tz.oila.length >= 2 && ta.bolalar[0].laqab === 'Ali' && tj.log['s1_' + bu[1]].e.length === 1 && ta.j.sovga[0].rasm === '[5023]' && L.every(s => s.length <= 3000),
    'tahlil: 2 oila, bola holati, log, rasm qisqartirilgan, satr ≤ 3000');
  // 🏆 0.7.6: guruh <email1> <email2> — ikki oilani bitta reyting guruhiga ulash
  ok(/Ikkita email/.test(await xato('guruh', { A1: 'admin@test.uz' }) || ''), "guruh: 2-email yo'q — tushunarli xato");
  USERS.push(user('UbosUID', 'bos@test.uz'));
  ok(/bulutda oila yo'q/.test(await xato('guruh', { A1: 'admin@test.uz', A2: 'bos@test.uz' }) || ''), "guruh: bulutda oilasi yo'q akkaunt — xato (hech narsa yozilmaydi)");
  const jA = j => JSON.parse(ST['oila/' + j].j);
  ST['oila/UadminUID'].j = JSON.stringify(Object.assign(jA('UadminUID'), { guruh: { kod: 'ABCDEFGH23', qoshildi: 1 } }));
  const tsA = ST['oila/UadminUID'].ts; L.length = 0; await run('guruh', { A1: 'admin@test.uz', A2: 'dost2@test.uz' });
  ok(jA('Ujav2UID').guruh.kod === 'ABCDEFGH23' && ST['oila/Ujav2UID'].q === 'admin' && ST['guruh/ABCDEFGH23/oilalar/Ujav2UID'] && ST['oila/UadminUID'].ts === tsA && jA('Ujav2UID').oila.nom === 'Dost oila' && ST['oila/Ujav2UID'].v === '0.7.4',
    "guruh: 1-oilaning mavjud guruhi (ABCDEFGH23) — 2-oila qo'shildi, oila hujjati (j) faqat guruh bilan o'zgardi, admin hujjati tegmadi");
  ok(/ABCDEFGH23/.test(L.join('\n')) && /Dost oila/.test(L.join('\n')), 'guruh: logda kod va oila nomlari');
  // boshqa guruhdan ko'chirish: dost ZZZZZZZZZ2 da edi (o'z bolasi + begona a'zo)
  ST['oila/UjavUID'].j = JSON.stringify(Object.assign(jA('UjavUID'), { guruh: { kod: 'ZZZZZZZZZ2' } }));
  ST['guruh/ZZZZZZZZZ2'] = { yaratdi: 'Ux', ts: 1 }; ST['guruh/ZZZZZZZZZ2/oilalar/UjavUID'] = { ts: 1 }; ST['guruh/ZZZZZZZZZ2/azo/s1'] = { uid: 'UjavUID', laqab: 'Sabo' }; ST['guruh/ZZZZZZZZZ2/azo/x9'] = { uid: 'Ux', laqab: 'Begona' };
  await run('guruh', { A1: 'admin@test.uz', A2: 'dost@test.uz' });
  ok(jA('UjavUID').guruh.kod === 'ABCDEFGH23' && !ST['guruh/ZZZZZZZZZ2/oilalar/UjavUID'] && !ST['guruh/ZZZZZZZZZ2/azo/s1'] && ST['guruh/ZZZZZZZZZ2/azo/x9'] && ST['guruh/ABCDEFGH23/oilalar/UjavUID'],
    "guruh: boshqa guruhdagi oila — u yerdan chiqarildi (faqat o'z a'zo yozuvi o'chdi), yangisiga qo'shildi");
  // ikkalasida ham guruh yo'q — yangi kod
  ST['oila/UadminUID'].j = JSON.stringify(Object.assign(jA('UadminUID'), { guruh: null })); ST['oila/Ujav2UID'].j = JSON.stringify(Object.assign(jA('Ujav2UID'), { guruh: null }));
  await run('guruh', { A1: 'admin@test.uz', A2: 'dost2@test.uz' }); const yk = jA('UadminUID').guruh && jA('UadminUID').guruh.kod;
  ok(/^[A-Z2-9]{10}$/.test(yk || '') && yk !== 'ABCDEFGH23' && jA('Ujav2UID').guruh.kod === yk && ST['guruh/' + yk].yaratdi === 'UadminUID' && ST['guruh/' + yk + '/oilalar/UadminUID'] && ST['guruh/' + yk + '/oilalar/Ujav2UID'],
    `guruh: ikkalasida guruh yo'q — yangi kod ${yk}, guruh hujjati va ikkala oila`);
  L.length = 0; await run('holat'); ok(L.join('\n').includes('🏆 guruh ' + yk), "holat: oila qatorida 🏆 guruh kodi");
  // ✈️ 0.7.7: telegram
  L.length = 0; await run('telegram'); ok(/hali qo'yilmagan/.test(L.join('\n')), "telegram: bo'sh — qo'yilmagan");
  await run('telegram', { A1: '@Bilim_Ega1' }); ok(ST['ilova/egasi'] && ST['ilova/egasi'].tg === 'Bilim_Ega1' && typeof ST['ilova/egasi'].ts === 'number', 'telegram @username → ilova/egasi {tg, ts}');
  await run('telegram', { A1: 'https://t.me/bilimjon_ota' }); ok(ST['ilova/egasi'].tg === 'bilimjon_ota', 'telegram: t.me havolasidan username');
  await run('telegram', { A1: '+998 90 123-45-67' }); ok(ST['ilova/egasi'].tg === '+998901234567', 'telegram: telefon raqami → +998901234567');
  ok(/username/.test(await xato('telegram', { A1: '@ab' }) || '') && /username/.test(await xato('telegram', { A1: 'salom dunyo' }) || ''), "telegram: noto'g'ri manzil rad");
  L.length = 0; await run('holat'); ok(L.join('\n').includes('✈️ Telegram (yangi oilalar yozadi): +998901234567'), 'holat: ✈️ Telegram qatori');
  await run('telegram', { A1: '-' }); ok(!ST['ilova/egasi'], "telegram - → o'chirildi");
  ok(/Noma'lum buyruq/.test(await xato('salom') || ''), "noma'lum buyruq — xato");
  L.length = 0; await run('yordam'); ok(L.join('').includes('statistika') && L.join('').includes('qoidalar') && L.join('').includes('telegram'), 'yordam: buyruqlar ro\'yxati');
  /* 📱 qurilma (14.12) */
  const fnv = s => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(16); };
  ST['oila/UjavUID'] = { j: JSON.stringify({ oila: { nom: 'Dost oila', kod: 'KOD123' }, pin: fnv('bilimjon|1234|KOD123'), tartib: ['s1'] }), ts: Date.now(), v: '0.8.0', q: 'TELEFON1' };
  ST['oila/UjavUID/bolalar/s1'] = { j: JSON.stringify(Object.assign(bola('s1', 'Sabo', {}), { qurilma: { id: 'KOMPYUT1', nom: 'Kompyuter', ts: 1 } })), ts: Date.now(), q: 'KOMPYUT1' };
  L.length = 0; await run('qurilma', { A1: 'dost@test.uz' }); const qdg = L.join('\n');
  ok(qdg.includes('TELE…') && qdg.includes('v0.8.0') && qdg.includes('egasi KOMP… «Kompyuter»'), 'qurilma: tashxis (oila yozgan qurilma, bola egasi)');
  L.length = 0; await run('qurilma', { A1: 'dost@test.uz', A2: 'pin 1234' }); ok(L.join('').includes('ADMIN PIN bilan MOS ✅') && !L.join('').includes('1234'), 'qurilma pin: mos, PIN logda yo\'q');
  L.length = 0; await run('qurilma', { A1: 'dost@test.uz', A2: 'pin 0000' }); ok(L.join('').includes('MOS EMAS'), 'qurilma pin: mos emas');
  L.length = 0; await run('qurilma', { A1: 'dost@test.uz', A2: 'Sabo TELE' }); ok(L.join('').includes('tasdiq kerak') && JSON.parse(ST['oila/UjavUID/bolalar/s1'].j).qurilma.id === 'KOMPYUT1', 'qurilma biriktirish: tasdiqsiz o\'zgarmaydi');
  await run('qurilma', { A1: 'dost@test.uz', A2: 'Sabo TELE', TASDIQ: 'HA' }); const qb = JSON.parse(ST['oila/UjavUID/bolalar/s1'].j).qurilma;
  ok(qb.id === 'TELEFON1' && qb.ts > 1 && ST['oila/UjavUID/bolalar/s1'].q === 'admin', 'qurilma biriktirish: TELEFON1, yangi ts, q=admin');
  ok(/topilmadi/.test(await xato('qurilma', { A1: 'dost@test.uz', A2: 'Sabo ZZZZ', TASDIQ: 'HA' }) || ''), "qurilma: noma'lum id rad");
  console.log(XATO ? `\n${XATO} ta xato` : '\nHAMMASI OK'); process.exit(XATO ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
