  /* ================= cables: cada pata hasta su pin ================= */
  const OPT = {cab: true, pb: true}; try { Object.assign(OPT, JSON.parse(localStorage.getItem('banco-armado') || '{}')); } catch (e) {}
  const TOPP = ['AREF', 'GND', 13, 12, 11, 10, 9, 8, null, 7, 6, 5, 4, 3, 2, 1, 0], BOTP = ['IOREF', 'RST', '3V3', '5V', 'GND', 'GND', 'VIN', null, 14, 15, 16, 17, 18, 19];
  const pinXYZ = k => { let i = k === 'GND' ? -1 : TOPP.indexOf(k); return i >= 0 ? [-1.52 + i * .24, .56, -1.75] : [-.72 + BOTP.indexOf(k) * .234, .56, 1.75]; };
  const PL = p => typeof p === 'number' ? (p < 14 ? ([3, 5, 6, 9, 10, 11].includes(p) ? '~' : '') + 'D' + p : 'A' + (p - 14)) : p === '3V3' ? '3.3V' : p;
  const COLS = [0xF2B90C, 0x2F7DE1, 0x2BA84A, 0xF08A24, 0x9B5DE5, 0x17B8C4, 0xE86AA6, 0x8BC34A, 0xB08968], C5 = 0xE5383B, CG = 0x3A4350, C12 = 0xFF7A1A;
  const spot = (p, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); p.add(o); return o; };
  /* mini protoboard: dos rieles (+ y −) y el centro para las resistencias */
  function protob(S, p, x, y, z, k = 1){
    const g = gr(p, x, y, z); g.scale.setScalar(k); b(g, 4.8, .4, 4.2, 0xDAD5C2); const T = tex(240, 210, c => { c.fillStyle = '#EDE9DA'; c.fillRect(0, 0, 240, 210); c.fillStyle = '#5B6470'; for (let r = 0; r < 11; r++) for (let q = 0; q < 22; q++) if (r !== 5) c.fillRect(9 + q * 10.4, 10 + r * 13.4, 4, 4); for (let r = 0; r < 2; r++) for (let q = 0; q < 22; q++) c.fillRect(9 + q * 10.4, 172 + r * 16, 4, 4); c.fillStyle = '#E5383B'; c.fillRect(4, 165, 232, 3); c.fillStyle = '#2F5FC4'; c.fillRect(4, 199, 232, 3); });
    const m = plane(g, 4.8, 4.2, T.t, 0, .41, 0); m.rotation.x = -PI / 2; m.material.transparent = false; const st = {g, n5: 0, ng: 0, nr: 0}; g.userData.pb = 1;
    st.r5 = () => spot(g, -2.15 + (st.n5++ % 21) * .208, .45, 1.38); st.rg = () => spot(g, -2.15 + (st.ng++ % 21) * .208, .45, 1.7);
    st.res = col => { const i = st.nr++, X = -2 + (i % 9) * .5, Z = -1.45 + (i / 9 | 0) * 1.5; const h = gr(g, X, .62, Z); cz(h, .1, .5, 0xE4CE9C); [-.14, 0, .12].forEach((q, j) => cz(h, .105, .05, [col, col, 0x7A4A21][j], 0, 0, q)); cz(h, .025, 1.1, 0xB8BEC2); return [spot(h, 0, 0, -.55), spot(h, 0, 0, .55)]; };
    S.pb = st; return g;
  }
  /* a dónde va cada pata, en el circuito que está en pantalla o en el proyecto guardado */
  function conns(ref, p){
    const c = ref.c, R = ROLE[c.type] || {}; if (!c.fake){ try { return guideFor(c).filter(x => x.leg).map(x => ({leg: x.leg, to: x.to, pin: x.pin, ok: x.st === 'ok'})); } catch (e) { return []; } }
    const src = ref.src || {}, pn = src.pines || {}; return TYPES[c.type].legs.filter(l => R[l.id]).map(l => { const r = R[l.id]; let q = null; if (r.to === 'pin'){ const v = pn[l.id]; q = v != null ? (/^A/.test(v) ? 14 + +v.slice(1) : +String(v).replace(/\D/g, '')) : r.kind === 'sda' ? 18 : r.kind === 'scl' ? 19 : SPIFIX[r.kind] ?? null; } return {leg: l.id, to: r.to, pin: q, ok: r.to !== 'pin' || q != null}; });
  }
  const legName = (c, id) => { const l = TYPES[c.type].legs.find(x => x.id === id); return l ? String(l.l || l.n).replace(/ \(.*/, '') : id; };
  const curve = pts => new THREE.CatmullRomCurve3(pts.map(q => q.isVector3 ? q : new THREE.Vector3(...q)), false, 'catmullrom', .18);
  function drive(S, first, second){ if (!first || !first.inner) return; const h = first.inner; first.pin = {e: spot(h, -.75, .3, .02), a: spot(h, -.4, .3, .02), b: spot(h, -.05, .3, .02)}; if (second) second.pin = {a: spot(h, .3, .3, .02), b: spot(h, .65, .3, .02), e: spot(h, 1, .3, .02)}; S.drv = {p12: spot(h, 1.4, .35, .02), g: spot(h, 1.75, .35, .02), o1: spot(h, -.95, .4, -.6), o2: spot(h, -.95, .4, -1.1), o3: spot(h, 2.15, .4, -.6), o4: spot(h, 2.15, .4, -1.1)}; }

  function wire(S, proj){
    const W = S.W = [], G = S.wg = new THREE.Group(), par = S.wp || S.r; par.add(G); S.L = []; if (!S.brd && !S.cw) return; S.r.updateMatrixWorld(true);
    const loc = o => par.worldToLocal(o.getWorldPosition(new THREE.Vector3())), AP = {}, ap = k => AP[k] || (AP[k] = spot(S.brd, ...pinXYZ(k))); let ci = 0, lane = 0;
    const sup = S.q.find(r => r.c.type === 'supply' && r.pin), s12 = S.q.find(r => r.c.type === 'supply12' && r.pin), rl = S.q.find(r => r.c.type === 'relay' && r.pin);
    const mkW = (a, z, col, r, la, lz, o = {}) => { const w = {a, z, col, r, la, lz, lane: lane++, ...o}; W.push(w); return w; };
    const five = () => S.pb ? S.pb.r5() : ap('5V'), gnd_ = () => S.pb ? S.pb.rg() : ap('GND');
    S.q.forEach(r => { if (r.c.type === 'resistor') return; const L = conns(r, proj), row = {r, it: []}; if (!L.length) return; const T = r.c.type; if (!r.pin && r.an){ r.pin = {}; L.forEach((x, i) => { r.pin[x.leg] = spot(r.an, (i - (L.length - 1) / 2) * .22, 0, 0); }); }
      L.forEach(x => { const A = r.pin && r.pin[x.leg], n = legName(r.c, x.leg); let col, lz, z = null; const inCar = T === 'l298n' && S.drv;
        if (inCar && (x.to === '5v' || x.to === 'gnd')) return;
        const nm = inCar && r.par2 ? ({e: 'ENB', a: 'IN3', b: 'IN4'})[x.leg] || n : n;
        if (!x.ok){ row.it.push([nm, 'sin conectar', '#9AA5B1']); return; }
        if (x.to === 'pin'){ col = COLS[ci++ % COLS.length]; lz = PL(x.pin); if (A && S.brd){ const rs = (ROLE[T][x.leg] || {}).res, pd = (ROLE[T][x.leg] || {}).pd; if (S.pb && rs){ const [p1, p2] = S.pb.res(0xD9473F); mkW(A, p2, col, r, nm, 'resistencia 220 Ω'); mkW(p1, ap(x.pin), col, r, '', lz); } else if (S.pb && pd){ const [p1, p2] = S.pb.res(0x7A4A21); mkW(A, p1, col, r, nm, ''); mkW(p1, ap(x.pin), col, r, '', lz); mkW(p2, S.pb.rg(), CG, r, '', '10 kΩ a GND', {sh: 1}); } else mkW(A, ap(x.pin), col, r, nm, lz, {rs: rs || pd}); } lz += (ROLE[T][x.leg] || {}).res ? ' (con 220 Ω)' : (ROLE[T][x.leg] || {}).pd ? ' (y 10 kΩ a GND)' : ''; }
        else if (x.to === 'gnd'){ col = CG; lz = 'GND'; if (T === 'supply') lz = 'GND del Arduino'; if (A && S.brd) mkW(A, gnd_(), col, r, nm, 'GND'); }
        else if (x.to === '5v'){ col = C5; if (T === 'servo' && sup){ lz = '+ de la fuente 5 V'; if (A) mkW(A, sup.pin.p, col, r, nm, 'fuente +'); } else { lz = '5V'; if (A && S.brd) mkW(A, five(), col, r, nm, '5V'); } }
        else if (x.to === '3v3'){ col = 0xF08AB0; lz = '3.3V (no 5V)'; if (A && S.brd) mkW(A, ap('3V3'), col, r, nm, '3.3V'); }
        else if (x.to === 'v12'){ if (T === 'supply12') return; col = C12; lz = '+12 V de la fuente'; if (A && s12) mkW(A, s12.pin.p, col, r, nm, '+12 V'); }
        else if (x.to === 'g12'){ if (T === 'supply12') return; col = CG; lz = '− de la fuente 12 V'; if (A && s12) mkW(A, s12.pin.n, col, r, nm, '− 12 V'); }
        else if (x.to === 'relayNO'){ col = C12; lz = 'NO del relé'; if (A && rl) mkW(A, rl.pin.o, col, r, nm, 'NO'); }
        else if (x.to === 'rail+' || x.to === 'pumpP'){ col = x.to === 'pumpP' ? C12 : C5; lz = x.to === 'pumpP' ? '+ de la carga' : T === 'supply' ? 'V+ de los servos' : 'riel +'; }
        row.it.push([nm, lz, '#' + new THREE.Color(col).getHexString()]); });
      if (row.it.length) S.L.push(row); });
    if (S.pb && S.brd && W.length){ mkW(ap('5V'), S.pb.r5(), C5, null, '5V', 'riel +', {sh: 1}); mkW(ap('GND'), S.pb.rg(), CG, null, 'GND', 'riel −', {sh: 1}); }
    /* pilas, driver y motores del carro */
    const row = (n, it) => S.L.push({r: {n, c: {}}, it: it.map(([a, z, c]) => [a, z, '#' + new THREE.Color(c).getHexString()])});
    if (S.bat && S.brd){ if (S.drv){ mkW(S.bat[0], S.drv.p12, C5, null, 'pilas +', '12V'); mkW(S.bat[1], S.drv.g, CG, null, 'pilas −', 'GND'); mkW(S.drv.p12, ap('VIN'), C5, null, '', 'VIN'); mkW(S.drv.g, ap('GND'), CG, null, '', 'GND'); row('Pilas (2 × 18650) e interruptor', [['+', '12V del L298N y VIN del Arduino', C5], ['−', 'GND del L298N y GND del Arduino', CG]]); } else { mkW(S.bat[0], ap('VIN'), C5, null, 'pilas +', 'VIN'); mkW(S.bat[1], ap('GND'), CG, null, 'pilas −', 'GND'); row('Pilas', [['+', 'VIN del Arduino', C5], ['−', 'GND del Arduino', CG]]); } }
    if (S.drv && S.tt){ const two = S.q.filter(r => r.c.type === 'l298n').length > 1; S.tt.forEach(([o, s]) => { const R = two && s > 0; mkW(R ? S.drv.o3 : S.drv.o1, spot(o, -1.6, 0, -.2), 0xE5383B, null, R ? 'OUT3' : 'OUT1', 'motor'); mkW(R ? S.drv.o4 : S.drv.o2, spot(o, -1.6, 0, .2), CG, null, R ? 'OUT4' : 'OUT2', 'motor'); }); row('Motores', two ? [['Izquierdos', 'OUT1 y OUT2', C5], ['Derechos', 'OUT3 y OUT4', C5]] : [['Motores', 'OUT1 y OUT2', C5]]); }
    (S.cw || []).forEach(([a, z, col, la, lz]) => mkW(a, z, col, null, la, lz)); if (S.cl) S.cl.forEach(([n, it]) => row(n, it));
    /* recorrido */
    S.r.updateMatrixWorld(true); const isP = new Set(S.pan || []);
    W.forEach(w => { const mat = new THREE.MeshToonMaterial({color: new THREE.Color(w.col).convertSRGBToLinear(), gradientMap: V3_GRAD}); mat.userData.lin = true; w.m = new THREE.Mesh(new THREE.BufferGeometry(), mat); w.m.frustumCulled = false; w.m.userData.ink = true; w.m.userData.fx = true; G.add(w.m);
      w.path = () => { const A = loc(w.a), Z = loc(w.z), k = (w.lane % 14) * .12, up = .45 + (w.lane % 5) * .13; if (w.sh || A.distanceTo(Z) < 1.2) return [A, A.clone().lerp(Z, .5).add(new THREE.Vector3(0, .35, 0)), Z];
        if (S.wp || !S.con || !w.r || INNER.has(w.r.c.type) || !w.la){ const h = Math.max(A.y, Z.y) + up; return [A, new THREE.Vector3(A.x * .85 + Z.x * .15, h, A.z * .85 + Z.z * .15), new THREE.Vector3(A.x * .15 + Z.x * .85, h, A.z * .15 + Z.z * .85), Z]; }
        const C = S.con, end = [new THREE.Vector3(Math.max(Z.x - .5, C.x + .2), 1.25 + k * .4, (Z.z + C.z - 2) / 2), new THREE.Vector3(Z.x, Z.y + .5, Z.z), Z];
        if (isP.has(w.r)) return [A, new THREE.Vector3(A.x, Math.max(.35, A.y - .5), A.z - .55), new THREE.Vector3((A.x + C.x) / 2, .4 + k * .5, Math.min(A.z - .6, C.z + 1) - k * .5), new THREE.Vector3(C.x - .3, .6 + k * .5, C.z - .8 - k), ...end];
        const g = .1 + (w.lane % 3) * .07, bk = C.z - 2.8 - k; return [A, ...(w.r.via || []).map(q => new THREE.Vector3(q[0] + k * .3, q[1], q[2])), ...(A.y > .9 && !w.r.via ? [new THREE.Vector3(A.x, A.y * .5, A.z + .06), new THREE.Vector3(A.x, .2, A.z + .12)] : []), new THREE.Vector3(Math.max(A.x + .4, C.x - 2.2), g, w.r.via ? bk * .6 + w.r.via[w.r.via.length - 1][2] * .4 : (A.z + bk) / 2), new THREE.Vector3(C.x - .4, g, bk), new THREE.Vector3(C.x + .4, .7, C.z - 2.2), ...end]; };
      w.draw = () => { const p = w.path(), cv = curve(p); w.m.geometry.dispose(); w.m.geometry = new THREE.TubeGeometry(cv, p.length * 6, S.wr || .055, 5); w.k = p[0].clone(); w.k2 = p[p.length - 1].clone(); if (w.rs && !w.rb){ w.rb = cyl(.1, .1, .5, 0xE4CE9C); w.rb.userData.fx = 1; G.add(w.rb); } if (w.rb){ const q = Math.min(.12, 1.2 / cv.getLength()); cv.getPointAt(q, w.rb.position); w.rb.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), cv.getTangentAt(q)); } }; w.draw(); });
    S.tick(() => { if (!G.visible) return; S.r.updateMatrixWorld(true); W.forEach(w => { if (loc(w.a).distanceToSquared(w.k) > .0009 || loc(w.z).distanceToSquared(w.k2) > .0009) w.draw(); if (w.t1) w.t1.position.copy(w.k).add(LIFT); if (w.t2) w.t2.position.copy(w.k2).add(LIFT); }); });
    G.visible = OPT.cab; if (S.xr) S.xr(OPT.cab);
  }
  const LIFT = new THREE.Vector3(0, .5, 0);
  /* resaltar los cables de una pieza y escribir a dónde llegan */
  function mark(S, r){
    if (!S || !S.W) return; S.sel = S.sel === r ? null : r; S.W.forEach(w => { ['t1', 't2'].forEach(k => { if (w[k]){ w.m.parent.remove(w[k]); w[k].material.map.dispose(); w[k].material.dispose(); w[k] = null; } }); const on_ = !S.sel || w.r === S.sel; w.m.material.transparent = !on_; w.m.material.opacity = on_ ? 1 : .1; w.m.material.depthTest = !(S.sel && on_); w.m.renderOrder = S.sel && on_ ? 5 : 0; w.m.material.needsUpdate = true;
      if (S.sel && on_){ const c = '#' + new THREE.Color(w.col).getHexString(); [['t1', w.la], ['t2', w.lz]].forEach(([k, s], i) => { if (!s) return; const t = v3Text(s, {size: 44, bg: c === '#f2b90c' || c === '#8bc34a' ? '#F2B90C' : c, color: c === '#f2b90c' || c === '#8bc34a' ? '#16202E' : '#fff', scale: .0068}); t.material.map.encoding = THREE.sRGBEncoding; t.userData.fx = 1; t.position.copy(i ? w.k2 : w.k).add(LIFT).add(new THREE.Vector3(0, (w.lane % 4) * .42, 0)); w.m.parent.add(t); w[k] = t; t.userData.off = (w.lane % 4) * .42; }); } });
  }
