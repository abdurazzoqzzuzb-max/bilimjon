/* Bilimjon 0.11.0 — admin «fan» buyrug'i (bola fanini masofadan o'chirish/yoqish). Soxta ombor. Ishga tushirish: node sinov/v0110/sinov_admin_fan.js */
'use strict';
const path = require('path');
const { ishla } = require(path.join(__dirname, '..', '..', 'admin', 'admin.js'));
let XATO = 0; const ok = (c, m) => { console.log((c ? '✅ ' : '❌ ') + m); if (!c) XATO++; };
const ST = {}, USERS = [{ uid: 'U1', email: 'oila@test.uz' }];
const snap = (p, d) => ({ id: p.split('/').pop(), exists: d != null, data: () => d == null ? undefined : JSON.parse(JSON.stringify(d)) });
const db = {
  doc: p => ({ get: async () => snap(p, ST[p]), set: async (d, o) => { ST[p] = o && o.merge ? Object.assign({}, ST[p] || {}, d) : Object.assign({}, d); } }),
  collection: p => ({ get: async () => { const pre = p + '/', docs = Object.keys(ST).filter(k => k.startsWith(pre) && !k.slice(pre.length).includes('/')).map(k => snap(k, ST[k])); return { docs, size: docs.length, forEach: f => docs.forEach(f) }; } })
};
const auth = { getUserByEmail: async e => { const u = USERS.find(x => x.email === e); if (!u) throw new Error("yo'q"); return u; } };
ST['oila/U1'] = { j: JSON.stringify({ oila: { nom: 'Sinov oila' }, tartib: ['s1', 's2'], guruh: { kod: 'ABCDEFGH23' } }), ts: 1, v: '0.10.0', q: 'tel' };
ST['oila/U1/bolalar/s1'] = { j: JSON.stringify({ id: 's1', laqab: 'Sabo', avatar: '🐼', daraja: 'g1' }) };
ST['oila/U1/bolalar/s2'] = { j: JSON.stringify({ id: 's2', laqab: 'Ali', avatar: '🦁', daraja: 'g0', fanOff: { ar: 1 } }) };
(async () => {
  const L = []; const log = s => L.push(s);
  await ishla('fan', { auth, db, log, A1: 'oila@test.uz', A2: 'sabo ar off' });
  let x = ST['oila/U1'], j = JSON.parse(x.j);
  ok(x.q === 'admin' && j.admFan && j.admFan.s1 && j.admFan.s1.ar === 1 && j.admFan.ts > 0, "fan … «sabo ar off» → j.admFan.s1.ar = 1, q:'admin' (laqab katta-kichik harfsiz)");
  ok(j.guruh && j.guruh.kod === 'ABCDEFGH23' && j.oila.nom === 'Sinov oila', "Oila hujjatining boshqa maydonlari (guruh, oila) saqlanadi");
  ok(L.some(s => /Sabo: «ar» O'CHIRILDI/.test(s)), 'Log: «Sabo: «ar» O\'CHIRILDI»');
  const ts1 = j.admFan.ts; await new Promise(r => setTimeout(r, 5));
  await ishla('fan', { auth, db, log, A1: 'oila@test.uz', A2: 's2 ar on' }); j = JSON.parse(ST['oila/U1'].j);
  ok(j.admFan.s1.ar === 1 && j.admFan.s2.ar === 0 && j.admFan.ts > ts1, 'Ikkinchi buyruq (id bilan, on): s2.ar = 0, s1 yozuvi saqlanadi, ts yangilanadi');
  let e1 = null; try { await ishla('fan', { auth, db, log, A1: 'oila@test.uz', A2: 'Yoq ar off' }); } catch (e) { e1 = e.message; }
  ok(e1 && /Bola topilmadi/.test(e1) && /Sabo \(s1\)/.test(e1), "Noma'lum bola — xato va oiladagi bolalar ro'yxati");
  let e2 = null; try { await ishla('fan', { auth, db, log, A1: 'oila@test.uz', A2: 'Sabo fizika off' }); } catch (e) { e2 = e.message; }
  ok(e2 && /Ishlatish/.test(e2), "Noma'lum fan — ishlatish yo'riqnomasi");
  console.log(XATO ? `❌ ${XATO} xato` : '✅ admin fan: hammasi o\'tdi'); process.exit(XATO ? 1 : 0);
})().catch(e => { console.log('❌ ' + e.stack); process.exit(1); });
