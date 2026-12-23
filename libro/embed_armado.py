# Mete la vista «Armado» (armado1/2/3.js) en index.html y Banco-Arduino.html. Se puede correr las veces que haga falta.
import os, re
D = os.path.dirname(os.path.abspath(__file__))
J = ''.join(open(os.path.join(D, f'armado{i}.js'), encoding='utf-8').read() for i in ('1', '_cables', '2', '3'))
A, Z = '/* ARMADO-INICIO */', '/* ARMADO-FIN */'
CA, CZ = '/* ARMADO-CSS */', '/* ARMADO-CSS-FIN */'
CSS = CA + '''
.armw{display:flex;flex-direction:column}.armw[hidden]{display:none}
.armv{position:relative;height:clamp(380px,56vh,600px);overflow:hidden}
.armv canvas{position:absolute;inset:0;width:100%;height:100%;display:block;cursor:grab;touch-action:none}
.armv .armh{position:absolute;left:14px;top:12px;font:500 11px var(--f-mono);letter-spacing:.06em;color:var(--muted);pointer-events:none}
.armv .arme{position:absolute;inset:0;display:grid;place-items:center;padding:24px;margin:0;text-align:center;color:var(--muted)}.armv .arme[hidden]{display:none}
.armb{position:absolute;right:12px;bottom:12px;display:flex;gap:4px;padding:4px;background:var(--co-bg);border:1px solid var(--line);border-radius:8px}
.armb i{width:1px;background:var(--line);margin:4px 2px}.armb .tg{width:auto!important;padding:0 9px;font:600 12px var(--f-body)!important;opacity:.55}.armb .tg[aria-pressed="true"]{opacity:1;background:var(--accent-soft)!important;color:var(--accent)!important}
.armcon{border-top:1px solid var(--line);padding:10px 12px;background:var(--surface)}.armcon[hidden]{display:none}.armcon summary{cursor:pointer;font:700 13.5px var(--f-body)}.armcon summary small{font-weight:400;color:var(--muted);margin-left:6px}.acg{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px;margin-top:9px}.aci{display:block;text-align:left;border:1px solid var(--line);border-radius:8px;background:var(--surface-2);color:var(--ink);padding:7px 9px;cursor:pointer;font:400 12.5px/1.5 var(--f-body)}.aci.on{outline:2.5px solid var(--accent)}.aci b{display:block;margin-bottom:2px}.aci span{display:block}.aci em{font-style:normal;font-weight:700}.aci i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;border:1px solid rgba(128,128,128,.6)}
.armb button{width:32px;height:30px;border:0;border-radius:5px;background:transparent;color:var(--ink);font:600 17px var(--f-body);cursor:pointer}.armb button:hover{background:var(--surface-2)}
.armstrip{display:flex;gap:10px;overflow-x:auto;padding:10px 12px;border-top:1px solid var(--line);background:var(--surface-2)}.armstrip[hidden]{display:none}
.armstrip .armc{flex:0 0 auto;width:210px;max-height:220px;overflow:auto;padding:8px 10px}.armstrip .armc>b{display:block;font:600 12.5px var(--f-body);margin-bottom:4px}
.armstrip .armc.hit{outline:3px solid var(--accent)}
.armdet{border:1px solid var(--line);border-radius:12px;background:var(--surface-2);margin:0 0 12px;overflow:hidden}.armdet .armv{height:min(46vh,380px)}
body.fs .panel.fsp .armw:not([hidden]){flex:1;min-height:0}body.fs .panel.fsp .armv{flex:1;height:auto;min-height:0}
@media (max-width:640px){.armw .armv{height:max(320px,96vw)}.armv .armh{display:none}.armdet .armv{height:78vw}}
''' + CZ
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
for f in ('index.html', 'Banco-Arduino.html'):
    p = os.path.join(D, '..', f); s = open(p, newline='', encoding='utf-8').read()
    if A in s:
        s = s[:s.index(A)] + A + '\n' + J + Z + s[s.index(Z) + len(Z):]
        s = s[:s.index(CA)] + CSS + s[s.index(CZ) + len(CZ):]
    else:
        s = rep(s, '\n/* ---------- módulos: inicio, proyectos, taller, asistente ---------- */', '\n' + A + '\n' + J + Z + '\n/* ---------- módulos: inicio, proyectos, taller, asistente ---------- */')
        s = rep(s, '.iso .hint{position:absolute;', CSS + '\n.iso .hint{position:absolute;')
        t = '<button type="button" role="tab" data-view="edit" aria-selected="false">'
        s = rep(s, t, '<button type="button" role="tab" data-view="arm" aria-selected="false"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="5" width="12" height="5" rx="1.2"/><circle cx="5" cy="12" r="1.8"/><circle cx="11" cy="12" r="1.8"/><path d="M8 5V2.5"/></svg>Armado</button>' + t)
        s = rep(s, '<div class="mat" id="mat">', '<div class="armw" id="armW" hidden><div id="arm"></div><div class="armstrip" id="armStrip" hidden></div></div>\n        <div class="mat" id="mat">')
        s = rep(s, "    box3.hidden = v !== 'iso';\n", "    box3.hidden = v !== 'iso';\n    $('#armW').hidden = v !== 'arm'; try { v === 'arm' ? ARM.show() : ARM.hide(); } catch (e) {}\n")
        s = rep(s, "try { ISO.changed(); } catch (e) {} };", "try { ISO.changed(); } catch (e) {} try { ARM.changed(); } catch (e) {} };")
        # página de cada proyecto: vista armada en vivo y botón directo
        s = rep(s, '''" src="${url}"><div><h3>''', '''" src="${url}"><div><div class="armdet" id="dArm" hidden></div><h3>''')
        s = rep(s, "    $('#dBack').onclick = () => { det.hidden = true; };\n", "    $('#dBack').onclick = () => { det.hidden = true; try { ARM.stopDetail(); } catch (e) {} };\n    if (it.src === 'lib' || it.src === 'man') try { const a = $('#dArm'); a.hidden = false; if (!ARM.detail(a, it.titulo)) a.hidden = true; } catch (e) {}\n")
        s = rep(s, '''<button type="button" class="btn" id="dFull">👀 Ver armado completo</button>''', '''<button type="button" class="btn" id="dArmB">🤖 Verlo armado y funcionando</button><button type="button" class="btn" id="dFull">👀 Ver el circuito completo</button>''')
        s = rep(s, "    $('#dFull').onclick = () => start(it, false);\n", "    $('#dFull').onclick = () => start(it, false);\n    $('#dArmB').onclick = () => { start(it, false); if (det.hidden){ ISO.setView('arm'); window.__nav && window.__nav('taller'); } };\n")
    open(p, 'w', newline='', encoding='utf-8').write(s); print('armado en', f)
