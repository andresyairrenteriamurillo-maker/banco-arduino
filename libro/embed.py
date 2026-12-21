# Mete los proyectos en index.html y en Banco-Arduino.html (primero corre export.py)
import json, os
D = os.path.dirname(os.path.abspath(__file__))
js = lambda f: json.dumps(json.load(open(os.path.join(D, f))), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
P, M = js('proyectos_libro.json'), js('proyectos_sin_arduino.json')
for f in ('index.html', 'Banco-Arduino.html'):
    H = os.path.join(D, '..', f)
    s = open(H, newline='').read()
    a = s.index('/* ---- proyectos del libro'); b = s.index('function findLibrary(text){')
    blk = s[a:b]
    blk = blk[:blk.index('LIB.push(...')] + 'LIB.push(...' + P + ');\n/* manualidades sin Arduino (categoría Palitos y ligas) */\nconst MANUAL = ' + M + ';\n'
    open(H, 'w', newline='').write(s[:a] + blk + s[b:])
    print('embebidos en', f)
