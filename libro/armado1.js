/* ================= Vista «Armado»: cada proyecto montado en su cuerpo real (chasis, puerta, tanque, consola…) ================= */
const ARM = (() => {
  if (typeof THREE === 'undefined') return {changed(){}, show(){}, detail(){}, image(){ return ''; }};
  const PI = Math.PI, WOOD = 0xC79A63, STK = 0xE9C48A, INK = 0x1D1F23, GREY = 0xDCE6EC, RED = 0xD9473F, BLUE = 0x2F7DE1;
  /* ---------- ayudas de dibujo (y = base de la pieza) ---------- */
  const add = (p, m, x = 0, y = 0, z = 0) => { m.position.set(x, y, z); p.add(m); return m; };
  const gr = (p, x, y, z, ry) => { const g = add(p, new THREE.Group(), x, y, z); if (ry) g.rotation.y = ry; return g; };
  const b = (p, w, h, d, col, x = 0, y = 0, z = 0, o) => add(p, box(w, h, d, col, o), x, y + h / 2, z);
  const cy = (p, r, h, col, x = 0, y = 0, z = 0, o, r2) => add(p, cyl(r2 ?? r, r, h, col, o), x, y + h / 2, z);
  const cz = (p, r, h, col, x = 0, y = 0, z = 0, o) => { const m = add(p, cyl(r, r, h, col, o), x, y, z); m.rotation.x = PI / 2; return m; };
  const cx = (p, r, h, col, x = 0, y = 0, z = 0, o) => { const m = add(p, cyl(r, r, h, col, o), x, y, z); m.rotation.z = PI / 2; return m; };
  const sp = (p, r, col, x = 0, y = 0, z = 0, o) => add(p, new THREE.Mesh(new THREE.SphereGeometry(r, 24, 16), M(col, o)), x, y, z);
  const tube = (p, pts, r, col) => add(p, new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(q => new THREE.Vector3(...q)), false, 'catmullrom', 0.25), pts.length * 8, r, 7), M(col)));
  const bar = (p, a, c, w, col, d) => { const A = new THREE.Vector3(...a), C = new THREE.Vector3(...c), L = A.distanceTo(C), m = box(w, L, d ?? w, col); m.position.copy(A).add(C).multiplyScalar(.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), C.clone().sub(A).normalize()); p.add(m); return m; };
  const pal = (p, x1, y1, x2, y2, z = 0, w = .42) => { const L = Math.hypot(x2 - x1, y2 - y1), m = box(L, w, .16, STK); m.position.set((x1 + x2) / 2, (y1 + y2) / 2, z); m.rotation.z = Math.atan2(y2 - y1, x2 - x1); p.add(m); return m; };
  const tex = (w, h, draw) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const x = cv.getContext('2d'); draw(x, w, h); const t = new THREE.CanvasTexture(cv); t.encoding = THREE.sRGBEncoding; return {t, cv, x}; };
  const plane = (p, w, h, t, x, y, z) => add(p, new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({map: t, transparent: true, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2})), x, y, z);
  function tx(p, s, x, y, z, h = .5, o = {}){
    const F = `700 48px "IBM Plex Sans", system-ui, sans-serif`, c0 = document.createElement('canvas').getContext('2d'); c0.font = F; const w = Math.ceil(c0.measureText(s).width) + 28;
    const T = tex(w, 64, c => { if (o.bg){ c.fillStyle = o.bg; c.fillRect(0, 0, w, 64); } c.font = F; c.fillStyle = o.col || '#16202E'; c.textBaseline = 'middle'; c.textAlign = 'center'; c.fillText(s, w / 2, 34); });
    const m = plane(p, h * w / 64, h, T.t, x, y, z); m.userData.w = h * w / 64; if (o.up) m.rotation.x = -PI / 2; return m;
  }
  const GLOW = tex(64, 64, c => { const g = c.createRadialGradient(32, 32, 2, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.35, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, 64, 64); }).t;
  const halo = (p, col, s, x, y, z) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({map: GLOW, color: new THREE.Color(col).convertSRGBToLinear(), transparent: true, opacity: 0, depthWrite: false})); m.material.userData.lin = true; m.scale.set(s, s, 1); m.userData.fx = true; return add(p, m, x, y, z); };
  const emi = (m, col, k) => { if (m && m.material && m.material.emissive){ m.material.emissive.set(col).convertSRGBToLinear(); m.material.emissiveIntensity = k; } };
  /* ---------- objetos comunes ---------- */
  function wheel(p, x, y, z, r = 1.5, w = .8){ const g = gr(p, x, y, z); cz(g, r, w, 0x2B3440); cz(g, r * .62, w + .06, 0xF4C430); for (let i = 0; i < 3; i++){ const s = box(r * 1.15, .16, w + .12, 0xC99A12); s.rotation.z = i * PI / 3; g.add(s); } return g; }
  function person(p, x, z, col = 0x4F8AD8, s = 1){ const g = gr(p, x, 0, z); g.scale.setScalar(s); [-.4, .4].forEach(k => b(g, .5, 2.2, .6, 0x33415A, k, 0, 0)); b(g, 1.7, 2.4, .9, col, 0, 2.2, 0); [-1.1, 1.1].forEach(k => b(g, .42, 2.1, .5, col, k, 2.4, 0)); sp(g, .75, 0xE8B98F, 0, 5.4, 0); const h = sp(g, .79, 0x3B2A20, 0, 5.55, -.12); h.scale.set(1, .85, 1); return g; }
  function phone(p, x, z, ry = 0){ const g = gr(p, x, 0, z, ry); const k = gr(g, 0, .3, 0); k.rotation.x = -.35; b(k, 2.6, 4.6, .3, INK, 0, 0, 0); b(k, 2.3, 4, .05, 0xEAF2FB, 0, .3, .16); [['▲', 0, 3], ['◀', -.75, 2.25], ['▶', .75, 2.25], ['▼', 0, 1.5]].forEach(([s, a, c]) => tx(k, s, a, c, .21, .7, {col: '#2F7DE1'})); return g; }
  function hand(p, x, y, z){ const g = gr(p, x, y, z); b(g, 1.5, 1.7, .5, 0xE8B98F, 0, 0, 0); for (let i = 0; i < 4; i++) b(g, .3, 1.2, .4, 0xE8B98F, -.57 + i * .38, 1.7, 0); const t = b(g, .32, 1.1, .4, 0xE8B98F, 1, .5, 0); t.rotation.z = -.6; b(g, 1.3, 1, .6, BLUE, 0, -1, 0); return g; }
  function plant(p, x, y, z, s = 1){ const g = gr(p, x, y, z); g.scale.setScalar(s); cy(g, .14, 3, 0x3C8D40, 0, 0, 0); [[-1, 1.4, .2, .7], [1, 1.9, -.1, -.7], [-.8, 2.5, -.3, .6], [.8, 2.9, .3, -.5], [0, 3.4, 0, 0]].forEach(([a, c, d, r]) => { const l = sp(g, .75, 0x57B25B, a, c, d); l.scale.set(1.2, .35, .7); l.rotation.z = -r; }); return g; }
  function toyCar(p, x, y, z, col = RED, s = 1){ const g = gr(p, x, y, z); g.scale.setScalar(s); b(g, 4.2, 1, 2, col, 0, .5, 0); b(g, 2.2, .9, 1.8, 0xBFE0F5, -.2, 1.5, 0); [-1.3, 1.3].forEach(a => [-1, 1].forEach(c => cz(g, .55, .4, INK, a, .55, c))); return g; }
  function tray(p, x, y, z, ry){ const g = gr(p, x, y, z, ry); b(g, 5.4, .18, 4, 0x26449A); b(g, 1, .8, .9, 0xB8BEC2, -2.4, .18, -.9, {m: .5}); b(g, .9, .7, .8, INK, -2.45, .18, 1.1); b(g, 2.4, .25, .55, INK, .9, .18, .9); b(g, 4, .35, .25, INK, .4, .18, -1.75); b(g, 3.2, .35, .25, INK, .8, .18, 1.75); tx(g, 'UNO', 1.2, .2, 0, .7, {col: '#FFFFFF', up: 1}); const lb_ = (L, x0, st, z) => { const T = tex(L.length * 40, 40, c => { c.fillStyle = '#fff'; c.font = '700 22px sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; L.forEach((k, i) => { if (k != null) c.fillText(typeof k === 'number' ? (k > 13 ? 'A' + (k - 14) : k) : k === 'IOREF' || k === 'AREF' ? '' : k === 'RST' ? '' : k, 20 + i * 40, 21); }); }); const m = plane(g, L.length * st, st, T.t, x0 + (L.length - 1) * st / 2, .2, z); m.rotation.x = -PI / 2; }; lb_(['AREF', 'GND', 13, 12, 11, 10, 9, 8, null, 7, 6, 5, 4, 3, 2, 1, 0], -1.52, .24, -1.45); lb_(['IOREF', 'RST', '3V', '5V', 'GND', 'GND', 'VIN', null, 14, 15, 16, 17, 18, 19], -.72, .234, 1.44); return g; }
  function room(p, w, h, d, o = {}){ b(p, w, .4, d, o.floor ?? 0xD9C3A0, 0, -.4, 0); b(p, w, h, .4, o.wall ?? 0xEEF1E6, 0, 0, -d / 2 - .2); if (o.side) b(p, .4, h, d, o.wall ?? 0xE3E8DA, -w / 2 - .2, 0, 0); }
  const base = (p, w, d, col = WOOD, x = 0, z = 0) => b(p, w, .5, d, col, x, -.5, z);

  /* ---------- estado de cada pieza (del simulador o de la demostración) ---------- */
  const has12 = () => comps.some(x => x.type === 'supply12');
  const c_ = r => r && r.c;
  const lb = r => { const c = c_(r); if (!c) return 0; if (c.fake) return c.b || 0; if (c.type === 'led' || c.type === 'rgb') return c.s && c.s.glow ? Math.min(1, (+c.s.glow.getAttribute('opacity') || 0) / .95) : 0; return c.m && c.m.ok ? lvl(c.m.pin) : 0; };
  const colr = r => { const c = c_(r); if (!c) return '#fff'; if (c.type === 'rgb') return c.fake ? (c.rgb || '#A24BE8') : (c.s && c.s.glow && c.s.glow.getAttribute('fill')) || '#fff'; if (c.type === 'led') return c.color === 'blanco' ? '#FFDF7A' : LEDCOL[c.color] || '#FF3B30'; return '#FFF2B0'; };
  const on = r => { const c = c_(r); return c ? !!(c.on || c.pressed) : false; };
  const val = (r, d = 0) => { const c = c_(r); return c && c.value != null ? +c.value : d; };
  const ang = r => { const c = c_(r); return c ? c.disp ?? 90 : 90; };
  const rot = r => { const c = c_(r); return c ? (c.type === 'stepper' ? c.ang || 0 : c.rot || 0) : 0; };
  const rel = r => { const c = c_(r); if (!c) return 0; if (c.fake) return c.rel || 0; if (!running){ c._b0 = null; return 0; } if (c._b0 == null){ const g = c.m && c.m.pin != null ? servoTargets[c.m.pin] : null; if (g == null || Math.abs(c.disp - g) > 1 || performance.now() - t0 < 350) return 0; c._b0 = c.disp; } return c.disp - c._b0; };
  const spd = r => { const c = c_(r); if (!c) return 0; if (c.fake) return .6; const m = c.m || {}; if (c.type === 'l298n'){ const a = m.ok ? lvl(m.p1) : 0, d = m.ok ? lvl(m.p2) : 0, e = m.pena == null ? (m.ok && running ? 1 : 0) : lvl(m.pena); return (a > 0 && !d ? 1 : d > 0 && !a ? -1 : 0) * e; } if (c.type === 'ventilador') return m.ok ? lvl(m.p1) - lvl(m.p2) : 0; return lvl(m.pin); };
  const ld = r => { const c = c_(r); if (!c) return false; if (c.fake) return !!c.relOn; if (c.type === 'relay') return !!c.relOn; const m = c.m || {}; return has12() && (m.mode === 'always' || (m.mode === 'relay' && m.relay && m.relay.relOn)); };
  const bz = r => { const c = c_(r); if (!c) return false; if (c.fake) return false; if (c.type === 'buzzer') return !!(c.s && c.s.waves && c.s.waves.classList.contains('buzz-on')); return lb(r) > 0; };

  /* ---------- pieza real, lista para montar ---------- */
  const UPR = new Set(['sonar', 'dht11', 'lm35', 'semaforo', 'seg7', 'fan12', 'battery', 'supply', 'supply12', 'relay0']);
  const boxOf = g => { g.updateMatrixWorld(true); const B = new THREE.Box3(), q = new THREE.Box3(), go = o => { if (o.userData.fx || o.userData.ink || o.isSprite) return; if (o.isMesh){ if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); B.union(q.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld)); } o.children.forEach(go); }; go(g); return B; };
  function seg(x, px, py, w, h, mask, col){ const t = w * .16, L = [[t, 0, w - 2 * t, t], [w - t, t, t, h / 2 - t], [w - t, h / 2, t, h / 2 - t], [t, h - t, w - 2 * t, t], [0, h / 2, t, h / 2 - t], [0, t, t, h / 2 - t], [t, h / 2 - t / 2, w - 2 * t, t]]; L.forEach((q, i) => { x.fillStyle = mask >> i & 1 ? col : 'rgba(255,255,255,.07)'; x.fillRect(px + q[0], py + q[1], q[2], q[3]); }); }
  function mk(S, ref, face){
    const c = ref.c, v3Pins = v3Model(c), inner = v3Pins.group, g = new THREE.Group(), kill = [];
    inner.updateMatrixWorld(true);
    inner.traverse(o => { if (o.isSprite) return kill.push(o); if (!o.isMesh) return; const q = new THREE.Box3().setFromObject(o), sz = q.getSize(new THREE.Vector3()), pr = o.geometry.parameters || {};
      if ((sz.x < .2 && sz.z < .28 && q.min.y < -.2) || q.max.y <= .06 || (pr.height === .3 && pr.depth === .32) || (c.type === 'l298n' && q.min.x > 2.25)) kill.push(o); });
    kill.forEach(o => o.parent && o.parent.remove(o));
    g.add(inner); live(S, ref, inner);
    if (face === 'f' && !UPR.has(c.type)) inner.rotation.x = PI / 2;
    if (face === 'u' && UPR.has(c.type) && !['battery', 'supply', 'supply12'].includes(c.type)) inner.rotation.x = -PI / 2;
    const q = boxOf(g), m = q.getCenter(new THREE.Vector3()), sz = q.getSize(new THREE.Vector3());
    ref.inner = inner; ref.pin = {}; { const lo = UPR.has(c.type) ? -9 : (face === 'f' ? q.min.z : q.min.y) + .07; Object.entries(v3Pins.pins).forEach(([k, v]) => { const o = new THREE.Object3D(); o.position.set(v.x, Math.max(v.y, .1, lo), v.z); inner.add(o); ref.pin[k] = o; }); }
    inner.position.x -= m.x;
    if (face === 'f'){ inner.position.y -= m.y; inner.position.z -= q.min.z; } else { inner.position.z -= m.z; inner.position.y -= q.min.y; }
    g.userData.ref = ref; g.userData.sz = sz; return g;
  }
  const canv = (S, inner, w, h, pw, ph, x, y, z, key, draw) => { const T = tex(w, h, () => {}), m = plane(inner, pw, ph, T.t, x, y, z); m.rotation.x = -PI / 2; let last; S.T.push(() => { const k = key(); if (k === last) return; last = k; T.x.clearRect(0, 0, w, h); draw(T.x, k); T.t.needsUpdate = true; }); return m; };
  function live(S, ref, g){
    const c = ref.c, kids = g.children.slice(), T = f => S.T.push(f);
    const lit = [];
    switch (c.type){
      case 'led': case 'rgb': { g.traverse(o => { if (o.isMesh && o.material.transparent && o.material.opacity < .9 && o.material.opacity > .1) lit.push(o); }); const h = halo(g, colr(ref), 3.4, 0, .9, 0);
        T(() => { const k = lb(ref), cl = colr(ref); lit.forEach(o => emi(o, cl, k * 1.5)); if (c.type === 'rgb') h.material.color.set(cl).convertSRGBToLinear(); h.material.opacity = k * .75; }); break; }
      case 'ledpow': case 'laser': { const h = halo(g, c.type === 'laser' ? '#FF3B30' : '#FFE58A', 4.4, 0, .6, -.45); T(() => { h.material.opacity = lb(ref) * .85; }); break; }
      case 'button': { const cap = kids.slice(-2); const y0 = cap.map(o => o.position.y); T(() => cap.forEach((o, i) => { o.position.y = y0[i] - (c.pressed ? .16 : 0); })); break; }
      case 'switch': { const k = kids.find(o => o.geometry && o.geometry.parameters.width === .42); T(() => { if (k) k.position.x = c.on ? .35 : -.35; }); break; }
      case 'pot': { const k = kids[kids.length - 1]; T(() => { const a = ((c.value ?? 512) / 1023 - .5) * -4.7; k.position.set(Math.sin(a) * .17, 1.62, -Math.cos(a) * .17); k.rotation.y = -a; }); break; }
      case 'servo': { const h = g.children.find(o => o.isGroup); T(() => { if (h) h.rotation.y = (ang(ref) - 90) * PI / 180; }); break; }
      case 'motor': { const h = gr(g, 1.75, .9, 0); b(h, .08, 1.5, .3, 0xF4C430, 0, -.75, 0); T(() => { h.rotation.x = rot(ref) * PI / 180; }); break; }
      case 'relay': { const k = kids.find(o => o.geometry && o.geometry.parameters.radiusTop === .09); T(() => emi(k, '#FF3B30', ld(ref) ? 1.2 : 0)); break; }
      case 'buzzer': case 'buzzact': { const w = [1, 1.45, 1.9].map(r => { const m = new THREE.Mesh(new THREE.TorusGeometry(r, .05, 6, 28), M(0xE8590C, {t: .9})); m.rotation.x = PI / 2; m.userData.fx = true; return add(g, m, 0, .9 + (r - 1) * .7, 0); }); T(t => { const k = bz(ref); w.forEach((m, i) => { m.visible = k && (t * 7 | 0) % 3 >= i - 1; }); }); break; }
      case 'pir': { const d = kids.find(o => o.geometry && o.geometry.type === 'SphereGeometry'); T(() => emi(d, '#FF3B30', on(ref) ? .45 : 0)); break; }
      case 'lcd': canv(S, g, 340, 92, 3.5, .95, 0, 1.79, -.8, () => { if (c.fake) return (c.txt || ['', '']).join('\n'); const sh = lcdShow[+c.addr || 39]; return sh && sh.bl !== false ? sh.lines.map(l => (l || '').slice(0, 16)).join('\n') : '\0'; }, (x, k) => { x.fillStyle = k === '\0' ? '#7FA54A' : '#B7E36A'; x.fillRect(0, 0, 340, 92); x.fillStyle = '#16321A'; x.font = '700 33px "IBM Plex Mono", Consolas, monospace'; x.textBaseline = 'middle'; k.split('\n').forEach((l, i) => { for (let j = 0; j < l.length && j < 16; j++) x.fillText(l[j], 8 + j * 20.4, 25 + i * 43); }); }); break;
      case 'oled': { let im = new Image(), T2 = tex(256, 128, () => {}); const m = plane(g, 2.3, 1.15, T2.t, 0, 1.56, -.45); m.rotation.x = -PI / 2; let last;
        T(() => { let k; if (c.fake) k = (c.txt || ['Hola']).join('\n'); else { const sh = oledShow[+c.addr || 60]; const e = c.s && c.s.oimg; k = sh && e ? e.getAttribute('href') : ''; } if (k === last) return; last = k; T2.x.fillStyle = '#050607'; T2.x.fillRect(0, 0, 256, 128); T2.t.needsUpdate = true; if (!k) return;
          if (c.fake){ T2.x.fillStyle = '#78D6FF'; T2.x.font = '700 30px sans-serif'; k.split('\n').forEach((l, i) => T2.x.fillText(l, 12, 48 + i * 40)); } else { im = new Image(); im.onload = () => { T2.x.imageSmoothingEnabled = false; T2.x.drawImage(im, 0, 0, 256, 128); T2.t.needsUpdate = true; need = 2; }; im.src = k; } }); break; }
      case 'tm1637': canv(S, g, 300, 104, 3, 1.05, .5, .57, -.9, () => c.fake ? '6,91,79,102' : (c.m && c.m.ok && running && c.lit ? c.seg || [0, 0, 0, 0] : [0, 0, 0, 0]).join(), (x, k) => { x.fillStyle = '#141414'; x.fillRect(0, 0, 300, 104); const v = k.split(',').map(Number); v.forEach((m, i) => seg(x, 18 + i * 66 + (i > 1 ? 14 : 0), 12, 46, 80, m, '#FF3B30')); if (v[1] & 128 || c.fake){ x.fillStyle = '#FF3B30'; x.fillRect(148, 34, 8, 8); x.fillRect(148, 62, 8, 8); } }); break;
      case 'seg7': { kids.filter(o => o.geometry.parameters.height === .12).forEach(o => g.remove(o)); const T2 = tex(150, 200, () => {}); plane(g, 2.1, 2.7, T2.t, 1.4, 1.6, .03); let last; T(() => { let k = 0; if (c.fake) k = 79; else (c.m && c.m.ps || []).forEach((p, i) => { if (c.m.ok && lvl(p) > 0) k |= 1 << i; }); if (k === last) return; last = k; T2.x.fillStyle = '#1D1F23'; T2.x.fillRect(0, 0, 150, 200); seg(T2.x, 32, 22, 86, 156, k, '#FF3B30'); T2.t.needsUpdate = true; }); break; }
      case 'max7219': kids.filter(o => /Cylinder/.test(o.geometry.type)).forEach(o => g.remove(o)); canv(S, g, 160, 160, 2.85, 2.85, .7, .72, -1.6, () => (c.fake ? [60, 66, 165, 129, 165, 153, 66, 60] : c.m && c.m.ok && running && c.awake ? c.rows : [0, 0, 0, 0, 0, 0, 0, 0]).join(), (x, k) => { x.fillStyle = '#1D1F23'; x.fillRect(0, 0, 160, 160); k.split(',').forEach((v, r) => { for (let q = 0; q < 8; q++){ x.fillStyle = v >> (7 - q) & 1 ? '#FF4036' : '#4a1d1a'; x.beginPath(); x.arc(10 + q * 20, 10 + r * 20, 7.5, 0, 7); x.fill(); } }); }); break;
      case 'neopixel': { const L = kids.filter(o => o.geometry.type === 'BoxGeometry' && o.geometry.parameters.width === .22), H = L.map(o => halo(g, '#fff', 1.1, o.position.x, .7, o.position.z)); T(t => L.forEach((o, i) => { let q = c.fake ? new THREE.Color().setHSL((i / 12 + t * .1) % 1, 1, .5).toArray().map(v => v * 255) : c.m && c.m.ok && running && c.px ? c.px[i] || [0, 0, 0] : [0, 0, 0]; const mx = Math.max(...q); const cl = mx ? `rgb(${q.map(v => Math.round(v / mx * 255)).join()})` : '#000'; emi(o, cl, mx ? .5 + mx / 255 : 0); H[i].material.color.set(cl).convertSRGBToLinear(); H[i].material.opacity = mx ? .4 + mx / 500 : 0; })); break; }
      case 'semaforo': { const L = kids.filter(o => /Cylinder/.test(o.geometry.type)), CL = ['#FF3B30', '#FFC400', '#2BD35A'], H = L.map((o, i) => halo(g, CL[i], 1.8, o.position.x, o.position.y, .25)); T(() => L.forEach((o, i) => { const k = c.fake ? (i === c.i ? 1 : 0) : c.m && c.m.ok ? lvl([c.m.p1, c.m.p2, c.m.p3][i]) : 0; emi(o, CL[i], k * 1.3); H[i].material.opacity = k * .8; })); break; }
      case 'ventilador': { const f = gr(g, .2, .9, -.6); kids.filter(o => o.geometry.type === 'BoxGeometry' && o.geometry.parameters.width === 1.6).forEach(o => { o.position.set(0, 0, 0); f.add(o); }); T(() => { f.rotation.y = rot(ref) * PI / 180; }); break; }
      case 'fan12': { const f = gr(g, 0, 1.5, .34); for (let i = 0; i < 3; i++){ const q = box(1.5, .3, .06, 0x9AA5B1); q.rotation.z = i * PI / 3; f.add(q); } T((t, dt) => { if (ld(ref)) f.rotation.z += dt * 14; }); break; }
      case 'lock12': { const k = kids.find(o => o.geometry.parameters.width === .7); T(() => { if (k) k.position.x = ld(ref) ? 1.05 : 1.6; }); break; }
      case 'keypad': canv(S, g, 256, 256, 3.05, 3.05, 0, .65, -2.3, () => c.lastKey && performance.now() - c.lastKey.t < 250 ? c.lastKey.rc : '', (x, k) => { x.font = '700 32px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; KP_KEYS.forEach((row, r) => row.forEach((s, q) => { const X = 27 + q * 67, Y = 27 + r * 67; if (k === '' + r + q){ x.fillStyle = 'rgba(245,197,24,.9)'; x.fillRect(X - 26, Y - 23, 52, 46); } x.fillStyle = /[A-D*#]/.test(s) ? '#fff' : '#16202E'; x.fillText(s, X, Y + 2); })); }); break;
      case 'huella': { const k = kids.find(o => o.geometry.parameters.width === 1.5); T(() => { const f = c.finger && performance.now() < c.finger.until; emi(k, f ? (c.finger.id ? '#2BD35A' : '#FF3B30') : '#2F7DE1', f ? 1 : c.fake || running ? .35 : 0); }); break; }
      case 'rfid': { const k = b(g, 3, .12, 2, 0xF4F6F8, 0, 1, -1.7); const s = b(k, 3, .02, .4, BLUE, 0, .06, -.5); T(() => { k.visible = !!(c.tap && performance.now() - c.tap.t < 1200); }); break; }
      case 'joystick': { const st = kids.filter(o => /Cylinder/.test(o.geometry.type)).slice(-2), q = gr(g, 0, .7, -.9); st.forEach(o => { o.position.y -= .7; o.position.z = 0; o.position.x = 0; q.add(o); }); T(() => { q.rotation.z = -((c.value ?? 512) - 512) / 512 * .45; q.rotation.x = -((c.vy ?? 512) - 512) / 512 * .45; }); break; }
      case 'encoder': { const k = b(g, .1, .05, .3, INK, .7, 1.3, -.8); T(() => { const a = (c.pos || 0) * .314; k.position.set(.7 + Math.sin(a) * .09, 1.32, -.7 - Math.cos(a) * .09); k.rotation.y = -a; }); break; }
      case 'stepper': { const h = gr(g, .9, 1.65, -2); b(h, 1.6, .12, .3, 0xF4C430, .5, -.06, 0); T(() => { h.rotation.y = -rot(ref) * PI / 180; }); break; }
      case 'vibmotor': T((t) => { g.rotation.z = lb(ref) > 0 ? Math.sin(t * 60) * .04 : 0; }); break;
      case 'hc05': { const h = halo(g, '#2F7DE1', 1.2, .5, .4, 0); T(t => { h.material.opacity = (running || c.fake) && Math.sin(t * 5) > 0 ? .9 : 0; }); break; }
    }
  }

  /* ---------- montaje ---------- */
  function newS(refs){
    const S = {r: new THREE.Group(), T: [], q: refs, F: [], fld: null};
    S.f = gr(S.r, 0, 0, 0);
    S.n = re => { const r = S.q.find(x => !x.used && re.test(x.n)); if (r) r.used = 1; return r; };
    S.t = (...ty) => { const r = S.q.find(x => !x.used && ty.includes(x.c.type)); if (r) r.used = 1; return r; };
    S.a = (...ty) => { const r = S.q.filter(x => !x.used && ty.includes(x.c.type)); r.forEach(x => { x.used = 1; }); return r; };
    S.has = ty => S.q.some(x => x.c.type === ty);
    S.tick = f => S.T.push(f);
    S.put = (ref, p, x, y, z, o = {}) => { if (!ref) return null; ref.used = 1; const w = gr(p, x, y, z, o.ry || 0), g = mk(S, ref, o.f ? 'f' : 'u'); if (o.rz) w.rotation.z = o.rz; if (o.rx) w.rotation.x = o.rx; w.add(g); w.scale.setScalar(o.s || 1); w.userData.ref = ref; if (!o.nc) S.F.push(w); return w; };
    S.sm = (k, v, dt, sp = 4) => { S['_' + k] = (S['_' + k] ?? v) + (v - (S['_' + k] ?? v)) * Math.min(1, dt * sp); return S['_' + k]; };
    return S;
  }
  const INNER = new Set(['relay', 'supply', 'supply12', 'l298n', 'acs712', 'ds3231', 'battery', 'pca9685', 'ds1302']);
  const CLS = ty => ['lcd', 'oled', 'tm1637', 'seg7', 'max7219', 'neopixel', 'semaforo'].includes(ty) ? 0 : ['led', 'rgb', 'ledpow', 'laser', 'laserrx'].includes(ty) ? 1 : ['button', 'switch', 'pot', 'keypad', 'joystick', 'encoder', 'tactil', 'slider'].includes(ty) ? 2 : 3;
  const short = s => { s = s.replace(/\s*\(.*?\)/g, ''); return s.length > 17 ? s.slice(0, 16) + '…' : s; };
  /* consola: panel inclinado con lo que se ve y se toca, y al lado una caja transparente con el Arduino */
  function consola(S, x0, z0, title){
    const all = S.q.filter(r => !r.used && r.c.type !== 'resistor'), pan = all.filter(r => !INNER.has(r.c.type)), inn = all.filter(r => INNER.has(r.c.type)); all.forEach(r => { r.used = 1; });
    const K = gr(S.r, x0, 0, z0), col = [0x2F6FB0, 0x2E8B7A, 0x8A5BB0, 0xB0632F, 0x3D6B4F][(title || '').length % 5]; let W = 0;
    if (pan.length){
      const cells = pan.map(r => { const g = mk(S, r, 'f'), s = {led: .95, rgb: .95, button: 1.05}[r.c.type] || (g.userData.sz.x > 3.8 ? .95 : .85); g.scale.setScalar(s); return {r, g, k: CLS(r.c.type), w: g.userData.sz.x * s, h: g.userData.sz.y * s, n: short(r.n)}; }).sort((a, c) => a.k - c.k);
      const rows = []; let cur = null;
      cells.forEach(e => { e.cw = Math.max(e.w, e.n.length * .235) + .6; if (!cur || cur.k !== e.k || cur.w + e.cw > 13.5){ cur = {k: e.k, w: 0, h: 0, it: []}; rows.push(cur); } cur.it.push(e); cur.w += e.cw; cur.h = Math.max(cur.h, e.h); });
      for (let i = rows.length - 1; i > 0 && cells.length > 3; i--){ const p = rows[i - 1], r = rows[i]; if (p.k > 0 && p.w + r.w <= 10.5 && Math.abs(p.h - r.h) < 1.4){ p.it.push(...r.it); p.w += r.w; p.h = Math.max(p.h, r.h); rows.splice(i, 1); } }
      W = Math.max(6, ...rows.map(r => r.w)) + 1; const TL = (() => { const w = String(title || 'Mi proyecto').split(' '), mx = Math.max(12, W * 2.7) | 0, L = ['']; w.forEach(x => { const l = L[L.length - 1]; if (l && (l + ' ' + x).length > mx) L.push(x); else L[L.length - 1] = l ? l + ' ' + x : x; }); return L; })(); let H = .55 + TL.length * .68 + rows.reduce((s, r) => s + r.h + 1.05, 0);
      const al = H > 9 ? .35 : .62, dz = H * Math.sin(al), dy = H * Math.cos(al), sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(0, .6); sh.lineTo(-dz, .6 + dy); sh.lineTo(-dz - .5, .6 + dy); sh.lineTo(-dz - .5, 0); sh.lineTo(0, 0);
      const ge = new THREE.ExtrudeGeometry(sh, {depth: W, bevelEnabled: false}); const bd = new THREE.Mesh(ge, M(col, {t: .999})); bd.rotation.y = -PI / 2; bd.position.set(W, 0, 0); K.add(bd); bd.scale.x = 1;
      /* con rotation.y = −90°: x de la forma → z */
      const pg = gr(K, W / 2, .6, 0); pg.rotation.x = -al; const pl_ = b(pg, W - .4, H - .3, .12, 0xF3F6F8, 0, .15, .02, {t: .999}); S.pan = pan; S.xr = v => { if (S.lid) S.lid.visible = !v; bd.material.opacity = v ? .3 : 1; pl_.material.opacity = v ? .5 : 1; };
      let y = H - .3; TL.forEach(l => { const m = tx(pg, l, 0, y - .32, .16, .62, {col: '#5D6975'}); if (m.userData.w > W - .7) m.scale.setScalar((W - .7) / m.userData.w); y -= .68; }); y -= .12;
      rows.forEach(r => { let x = -r.w / 2; r.it.forEach(e => { e.g.position.set(x + e.cw / 2, y - r.h / 2, .14); pg.add(e.g); tx(pg, e.n, x + e.cw / 2, y - r.h - .32, .16, .46); x += e.cw; }); y -= r.h + 1.05; });
    }
    const X = W ? W + .5 : 0, ig = inn.map(r => { const g = mk(S, r, 'u'); g.scale.setScalar(.8); return g; }), iw = ig.reduce((s, g) => s + g.userData.sz.x * .8 + .4, 0), PBW = OPT.pb && !S.ard ? 5.1 : 0, TW = 6.4 + iw + PBW, tg = gr(K, X, 0, -2.4);
    b(tg, TW, .3, 4.8, 0xB9C4CE, TW / 2, 0, 0); if (!S.ard) S.brd = tray(tg, 3.2, .35, 0); if (PBW) protob(S, tg, 8.6, .3, 0); let ix = 6.2 + PBW; ig.forEach(g => { const w = g.userData.sz.x * .8; g.position.set(ix + w / 2, .35, 0); ix += w + .4; tg.add(g); });
    const lid = b(tg, TW, 2.3, 4.8, 0xBFE0F5, TW / 2, .3, 0, {t: .16}); lid.userData.clear = 1; S.lid = lid; S.ard = 1;
    if (!S.xr) S.xr = v => { lid.visible = !v; }; S.con = {x: x0 + X + .3, z: z0 - 2.4, w: TW}; return K;
  }
  /* plataforma de un vehículo: Arduino y lo que falte, acostados encima */
  function deck(S, p, x0, x1, z0, z1, y, k = .72){
    const it = S.q.filter(r => !r.used && r.c.type !== 'resistor'); let first = true; const L = []; it.forEach(r => { r.used = 1; if (r.c.type === 'l298n'){ if (!first) return; first = false; } const g = mk(S, r, r.c.type === 'mpu6050' ? 'u' : 'u'); g.scale.setScalar(k); L.push([g, g.userData.sz.x * k, g.userData.sz.z * k]); });
    const a = new THREE.Group(); S.brd = tray(a, 0, 0, 0); a.scale.setScalar(k); if (OPT.pb && !S.nopb){ const q = new THREE.Group(); protob(S, q, 0, 0, 0, k * .62); L.push([q, 4.9 * k * .62, 4.3 * k * .62]); } L.unshift([a, 5.7 * k, 4.2 * k]); S.ard = 1; S.wp = p; S.wr = .045; const dv = S.q.filter(r => r.c.type === 'l298n'); if (dv.length){ if (dv[1]) dv[1].par2 = 1; drive(S, dv[0], dv[1]); }
    let x = x0, z = z0, rh = 0; L.forEach(([g, w, d]) => { if (x + w > x1 + .3 && x > x0){ x = x0; z += rh + .2; rh = 0; } add(p, g, x + w / 2, y, z + d / 2); x += w + .25; rh = Math.max(rh, d); });
  }
