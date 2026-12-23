# Reparte los proyectos en 3 libros según su complejidad (6°-7°, 8°-9°, 10°-11°).
import re
PESO = {'relay': .8, 'supply12': 1, 'l298n': .9, 'huella': 1, 'rfid': 1, 'keypad': .8, 'mpu6050': 2, 'hc05': .8, 'stepper': .8, 'hx711': .8, 'max7219': .8, 'oled': .6, 'lcd': .3, 'neopixel': .5, 'tm1637': .4, 'seg7': .6, 'irrx': .6, 'encoder': .5, 'ds3231': .6, 'bmp280': .5, 'acs712': .6, 'joystick': .3, 'servo': .25, 'sonar': .4, 'ph': .5, 'turbidez': .4, 'ds18b20': .4}
def puntaje(p):
    c = p.get('codigo') or ''; t = [x['tipo'] for x in p.get('componentes', [])]
    n = len([l for l in c.split('\n') if l.strip()])
    s = p['nivel'] * 1.6 + n / 16 + len(t) * .18 + sum(PESO.get(x, 0) for x in set(t))
    s += .5 * len(re.findall(r'#include', c)) + .4 * ('millis()' in c) + .35 * len(re.findall(r'^\w[\w ]*\([^;]*\) *\{', c, re.M)[2:])
    return s
def reparte(P):
    orden = sorted(range(len(P)), key=lambda i: (puntaje(P[i]), i)); T = {}
    dificil = lambda p: 'supply12' in [x['tipo'] for x in p.get('componentes', [])]
    delicado = lambda p: '18650' in ' '.join(p.get('materiales_extra') or p.get('materiales') or [])
    n = len(P)
    for k, i in enumerate(orden): T[i] = 1 if k < 92 else 2 if k < 180 else 3
    for i, p in enumerate(P):
        if p['nivel'] == 1: T[i] = 1 if puntaje(p) < 4.6 else min(T[i], 2)
        if delicado(p): T[i] = 3
        elif dificil(p): T[i] = max(T[i], 2)
        if 'relé' in ' '.join(p.get('materiales') or []): T[i] = max(T[i], 2)
        if p['nivel'] == 3: T[i] = max(T[i], 2)
    return T
if __name__ == '__main__':
    import json, collections
    P = json.load(open('proyectos_libro.json')) + json.load(open('proyectos_sin_arduino.json')); T = reparte(P); print(collections.Counter(T.values()))
    for t in (1, 2, 3):
        L = sorted((i for i in T if T[i] == t), key=lambda i: puntaje(P[i])); print(t, collections.Counter(P[i]['nivel'] for i in L)); print('  fáciles:', [P[i]['titulo'] for i in L[:7]]); print('  difíciles:', [P[i]['titulo'] for i in L[-14:]])
