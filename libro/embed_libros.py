# Pone en index.html y Banco-Arduino.html la ventana para escoger el libro por grados. Se puede correr las veces que haga falta.
import os, re
D = os.path.dirname(os.path.abspath(__file__)); U = 'https://andresyairrenteriamurillo-maker.github.io/banco-arduino/'
A, Z = '<!-- LIBROS-INICIO -->', '<!-- LIBROS-FIN -->'
L = [('Talleres-Arduino-6-7.pdf', '6° y 7°', '#0E7C66', '91 talleres para explorar: armar, observar y responder.'), ('Talleres-Arduino-8-9.pdf', '8° y 9°', '#1F4FA8', '93 talleres para comprender y modificar el programa.'), ('Talleres-Arduino-10-11.pdf', '10° y 11°', '#5B2A86', '85 talleres para calcular, analizar y diseñar.')]
H = A + '''
<style>.lbm{position:fixed;inset:0;z-index:90;background:rgba(8,14,12,.6);display:flex;align-items:center;justify-content:center;padding:16px}.lbm[hidden]{display:none}
.lbc{background:var(--surface);color:var(--ink);border-radius:18px;width:min(760px,100%);max-height:calc(100vh - 32px);overflow:auto;padding:18px}
.lbc h2{margin:0;font-family:var(--f-disp);font-size:22px}.lbh{display:flex;justify-content:space-between;align-items:center;gap:12px}.lbc p{margin:6px 0 14px;color:var(--muted)}
.lbg{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.lbg a{display:block;border-radius:14px;padding:16px;color:#fff;text-decoration:none}.lbg small{display:block;opacity:.9}.lbg b{display:block;font-size:26px;margin:2px 0 6px}.lbg span{display:block;font-size:14px;line-height:1.4}.lbg em{display:block;margin-top:10px;font-style:normal;font-weight:700}.lbg a:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.lbc .otro{display:inline-block;margin-top:14px;color:var(--ink)}</style>
<div class="lbm" id="librosM" hidden role="dialog" aria-modal="true" aria-labelledby="librosT"><div class="lbc"><div class="lbh"><h2 id="librosT">📕 Libros de talleres</h2><button type="button" class="btn" id="librosX">Cerrar</button></div>
<p>Escoge tu grado. Los tres empiezan con los mismos fundamentos y los mismos cuatro talleres.</p><div class="lbg">''' + ''.join(f'<a href="{U}{f}" target="_blank" rel="noopener" style="background:{c}"><small>Grados</small><b>{g}</b><span>{t}</span><em>Abrir PDF →</em></a>' for f, g, c, t in L) + f'''</div>
<a class="otro" href="{U}Libro-Banco-Arduino-2026-2027.pdf" target="_blank" rel="noopener">Libro completo anterior (261 proyectos, sin actividades)</a></div></div>
<script>(function(){{var m=document.getElementById('librosM'),x=document.getElementById('librosX'),v=null;function c(){{m.hidden=true;v&&v.focus&&v.focus()}}
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href="#libros"]');if(a){{e.preventDefault();v=a;m.hidden=false;x.focus()}}else if(e.target===m||e.target===x)c()}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!m.hidden)c()}});}})();</script>
''' + Z
for f in ('index.html', 'Banco-Arduino.html'):
    p = os.path.join(D, '..', f); s = open(p, encoding='utf-8').read()
    s = re.sub(re.escape(A) + '.*?' + re.escape(Z) + '\n?', '', s, flags=re.S)
    old = U + 'Libro-Banco-Arduino-2026-2027.pdf'
    s = s.replace(f'href="{old}" target="_blank" rel="noopener" download', 'href="#libros"').replace(f'href="{old}" target="_blank" rel="noopener"', 'href="#libros"')
    s = s.replace(f"lb.href = '{old}'; lb.target = '_blank'; lb.rel = 'noopener';", "lb.href = '#libros';").replace("lb.title = 'Descargar el libro imprimible con los 205 proyectos paso a paso'", "lb.title = 'Libros de talleres por grados, para imprimir'").replace("lb.textContent = '📕 Libro PDF'", "lb.textContent = '📕 Libros'")
    s = s.replace('<span>📕</span>Libro</a>', '<span>📕</span>Libros</a>').replace('Libro 2026 – 2027</span><span class="td">Los proyectos explicados paso a paso, listos para imprimir (PDF).</span><span class="tg">Descargar →', 'Libros por grados</span><span class="td">Talleres para 6°-7°, 8°-9° y 10°-11°, listos para imprimir (PDF).</span><span class="tg">Escoger →')
    s = s.replace('title="Libro imprimible con todos los proyectos explicados paso a paso">📕 Descargar libro (PDF)', 'title="Libros de talleres por grados, para imprimir">📕 Libros por grados (PDF)')
    i = s.rindex('</body>'); s = s[:i] + H + '\n' + s[i:]
    s = re.sub(r'versión 2026\.12\.23-\d{4}', 'versión 2026.12.23-1130', s)
    assert s.count('href="#libros"') >= 3, f; open(p, 'w', encoding='utf-8').write(s); print(f, s.count('#libros'))
