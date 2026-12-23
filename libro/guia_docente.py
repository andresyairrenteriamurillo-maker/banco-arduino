# -*- coding: utf-8 -*-
"""Guía del docente: respuestas de los talleres (usa clave_N.json y paginas_N.json que deja build_book.py)."""
import json, os, html
D = os.path.dirname(os.path.abspath(__file__)); E = html.escape; J = lambda f: json.load(open(os.path.join(D, f)))
G = {1: ('6° y 7°', 'Explorar', '#0E7C66', '20 a 40'), 2: ('8° y 9°', 'Comprender y modificar', '#1F4FA8', '30 a 45'), 3: ('10° y 11°', 'Analizar y diseñar', '#5B2A86', '45 a 60')}
h = '''<!doctype html><meta charset="utf-8"><style>body{font:9.6pt/1.4 Inter,Arial,sans-serif;color:#16202E;margin:0}h1{font-size:25pt;margin:0 0 6pt}h2{font-size:18pt;margin:0 0 8pt;break-before:page}
table{border-collapse:collapse;width:100%;margin:6pt 0 12pt}td,th{border:1px solid #D5DCE4;padding:4pt 7pt;text-align:left;vertical-align:top}th{background:#F0F3F7}
.t{break-inside:avoid;border-bottom:1px solid #D5DCE4;padding:6pt 0}.t b.h{font-size:10.4pt}.t span{color:#5B6673;font-size:8.6pt}.t ol{margin:2pt 0 0;padding-left:16pt}.n{color:#5B6673;font-style:italic}</style>
<h1>Guía del docente</h1><p><b>Banco Arduino · Talleres 2026 – 2027 · Ing. Jair Murillo</b></p>
<p>Aquí están las respuestas de las actividades de los tres libros. Las preguntas abiertas (dibujos, predicciones y diseños propios) aparecen como «respuesta libre».</p>
<table><tr><th>Libro</th><th>Enfoque</th><th>Talleres</th><th>Cómo se evalúa</th></tr>'''
ev = {1: 'Autoevaluación con caritas', 2: 'Lista de chequeo: sí, en parte, aún no', 3: 'Rúbrica de 1 a 5: montaje, análisis, programa y diseño'}
K = {t: J(f'clave_{t}.json') for t in G}
for t, g in G.items(): h += f'<tr><td><b>Grados {g[0]}</b></td><td>{g[1]}</td><td>{len(K[t])}</td><td>{ev[t]}</td></tr>'
h += '''</table><p><b>Cómo llevar un taller en clase</b></p><ol><li>Lean juntos la idea y conversen la pregunta de «Antes de empezar».</li><li>Armen primero en el simulador; después, con piezas reales.</li><li>Revise las conexiones de cada grupo antes de conectar el USB o las pilas.</li><li>Dejen las actividades escritas y cierren con el reto y la evaluación.</li></ol>
<p>En las lecturas de sensores reales los valores cambian según la pieza y el lugar. Acepte respuestas cercanas si el procedimiento es correcto.</p>'''
for t, g in G.items():
    pg = J(f'paginas_{t}.json'); h += f'<h2 style="color:{g[2]}">Grados {g[0]}</h2>'
    for n, (ti, rs) in sorted(K[t].items(), key=lambda x: int(x[0])):
        h += f'<div class="t"><b class="h">Taller {n}. {E(ti)}</b> <span>página {pg.get("P" + n, "–")}</span><ol>' + ''.join(f'<li>{E(r)}</li>' if r else '<li class="n">Respuesta libre.</li>' for r in rs) + '</ol></div>'
open(os.path.join(D, 'book', 'body.html'), 'w').write(h)
