# Palitos y ligas: maquetas muy sencillas con palitos de paleta, ligas (cauchitos) y motores.
# P(...) = con Arduino; M(...) = sin Arduino (solo manualidad). Cada uno lleva pasos de construcción y un dibujo.
from p_base import *
import math
CAT = 'Palitos y ligas'
MANUAL = []

# ---------- dibujos ----------
def palo(x1, y1, x2, y2, w=9, c='#E9C48A'):
    a = f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-linecap="round"'
    return f'<line {a} stroke="#9A6B2F" stroke-width="{w+2}"/><line {a} stroke="{c}" stroke-width="{w}"/>'
def liga(x, y, rx=5, ry=9): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#D6336C" stroke-width="3"/>'
def cuerda(d, c='#D6336C', w=3): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def rueda(x, y, r=17): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2B3440"/><circle cx="{x}" cy="{y}" r="{r*.5}" fill="#F4C430"/><circle cx="{x}" cy="{y}" r="2.5" fill="#2B3440"/>'
def servo(x, y): return f'<rect x="{x-7}" y="{y+6}" width="48" height="5" rx="1" fill="#1D5FBF"/><rect x="{x}" y="{y}" width="34" height="26" rx="3" fill="#2F7DE1" stroke="#1D4E94"/><circle cx="{x+9}" cy="{y}" r="6" fill="#fff" stroke="#1D4E94"/>'
def motor(x, y): return f'<rect x="{x}" y="{y}" width="36" height="20" rx="5" fill="#AEB8C2" stroke="#5D6975"/><rect x="{x+36}" y="{y+8}" width="10" height="4" fill="#5D6975"/>'
def helice(x, y, h=30): return f'<ellipse cx="{x}" cy="{y-h/2}" rx="5" ry="{h/2}" fill="#29A3D9"/><ellipse cx="{x}" cy="{y+h/2}" rx="5" ry="{h/2}" fill="#29A3D9"/><circle cx="{x}" cy="{y}" r="4" fill="#16202E"/>'
def caja(x, y, w, h, c='#D9B98C', r=3): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="#7A6240"/>'
def bola(x, y, r=8, c='#fff'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#5D6975"/>'
def t(x, y, s, a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
def va(d): return f'<path d="{d}" fill="none" stroke="#2B8A3E" stroke-width="3" stroke-linecap="round" marker-end="url(#fl)"/>'
def piso(y=170): return f'<line x1="10" y1="{y}" x2="310" y2="{y}" stroke="#B7C3CF" stroke-width="2"/>'
def S(*p):
    return ('<svg viewBox="0 0 320 200" xmlns="http://www.w3.org/2000/svg" role="img" font-family="sans-serif" font-size="12" font-weight="600" fill="#16202E">'
            '<defs><marker id="fl" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2B8A3E"/></marker></defs>' + ''.join(p) + '</svg>')

def A(titulo, nivel, keys, idea, comps, code, explica, reto, mat, pasos, dibujo, notas=()):
    P(titulo, CAT, nivel, keys, idea, comps, code, explica, reto, notas=notas, extra=mat)
    PROJ[-1].update(pasos=pasos, dibujo=dibujo)
def M(titulo, nivel, keys, idea, explica, reto, mat, pasos, dibujo, notas=()):
    MANUAL.append(dict(titulo=titulo, cat=CAT, nivel=nivel, keys=keys, idea=idea, explica=explica, reto=reto,
                       materiales=mat, pasos=pasos, dibujo=dibujo, notas=list(notas)))

N_MOTOR = 'En la vida real no conectes el motor directo al pin: usa un transistor TIP120 con un diodo 1N4007, o un módulo L298N, y pilas aparte para el motor. Une el GND de las pilas con el GND del Arduino.'
N_SILI = 'La silicona caliente quema: pide ayuda a un adulto o al docente.'
N_2S = 'Con 2 servos usa una fuente externa de 5 V y une su GND con el del Arduino.'

# ================= SIN ARDUINO =================
M('Catapulta de palitos y ligas', 1, ['catapulta', 'catapulta de palitos', 'lanzador', 'ligas'],
  'Una catapulta que lanza bolitas de papel, solo con palitos, ligas y una tapa.',
  'Al bajar el palito de arriba se dobla y guarda energía elástica. Al soltarlo, esa energía pasa a la bolita y sale volando.',
  'Cambia el montón a 4 o a 10 palitos y mide con cuál llega más lejos.',
  ['9 palitos de paleta', '5 ligas', '1 tapa de botella', 'Bolitas de papel o algodón', 'Pegante'],
  ['Haz un montón con 7 palitos y amárralo con una liga en cada punta.',
   'Junta los otros 2 palitos y amárralos con una liga en una sola punta, para que abran como una boca.',
   'Mete el montón dentro de esa boca, atravesado, y empújalo hacia la punta amarrada.',
   'Sujeta el cruce con 2 ligas en forma de X.',
   'Pega la tapa en la punta del palito de arriba.',
   'Pon la bolita en la tapa, baja el palito con un dedo y suelta.'],
  S(piso(), palo(50,160,250,160), palo(50,154,245,78), ''.join(palo(148,150-i*8,166,150-i*8,7) for i in range(4)), liga(55,157), liga(157,136,17,30), caja(226,66,30,12,'#E8590C'), bola(241,58), va('M262 60 Q285 30 300 48'), t(157,188,'montón de 7 palitos'), t(58,140,'liga'), t(215,48,'tapa')),
  ['Usa solo bolitas de papel o algodón y nunca apuntes a la cara.'])

M('Carro impulsado por una liga', 1, ['carro de liga', 'carro de cauchito', 'carro sin pilas', 'carro de palitos'],
  'Un carro que avanza solo con la fuerza de una liga enrollada, sin pilas.',
  'Al girar las ruedas hacia atrás la liga se enrolla en el eje y se estira. Cuando sueltas el carro, la liga se desenrolla y hace girar las ruedas.',
  'Haz una carrera: ¿avanza más con una liga o con dos unidas?',
  ['6 palitos de paleta', '4 tapas de botella (ruedas)', '2 palos de pincho (ejes)', '1 pitillo', '1 liga larga', 'Silicona'],
  ['Pega 2 palitos largos en paralelo, separados unos 5 cm, con 2 palitos cortados atravesados.',
   'Corta 4 pedacitos de pitillo y pégalos debajo, dos adelante y dos atrás.',
   'Pasa un palo de pincho por los pitillos de cada lado y pega una tapa en cada punta.',
   'Pega un pedacito de palito en el centro del eje de atrás: será el gancho.',
   'Amarra la liga al palito de adelante.',
   'Engancha la otra punta en el gancho, gira las ruedas hacia atrás varias vueltas y suelta.'],
  S(piso(), palo(60,130,260,130), rueda(85,150,20), rueda(235,150,20), cuerda('M85 122 L228 146'), cuerda('M85 122 L85 128'), palo(235,150,235,138,4), va('M60 95 L25 95'), t(160,112,'liga estirada'), t(235,190,'eje con gancho'), t(85,190,'rueda libre')),
  [N_SILI, 'Si las ruedas patinan, ponles una liga alrededor como llanta.'])

M('Lancha de paletas con liga', 1, ['lancha', 'barco', 'bote de paletas', 'barco de palitos'],
  'Una lancha que navega en una tina girando una paleta con una liga retorcida.',
  'La liga retorcida quiere volver a su forma: al hacerlo gira la paleta, que empuja el agua hacia atrás y la lancha avanza.',
  'Prueba con una paleta más grande y mira si va más rápido o más lento.',
  ['8 palitos de paleta', '1 liga', '1 pedazo de icopor o corcho', 'Silicona'],
  ['Pon 5 palitos juntos, uno al lado del otro, y pega 1 atravesado para unirlos.',
   'Pega un palito a cada lado, de modo que salgan unos 5 cm por detrás.',
   'Pega el icopor debajo para que flote.',
   'Pon la liga entre las dos puntas que salen por detrás.',
   'Corta un pedazo de palito de 4 cm y mételo en medio de la liga.',
   'Da vueltas a la paleta, pon la lancha en el agua y suéltala.'],
  S('<rect x="0" y="130" width="320" height="70" fill="#CFE8F7"/>', caja(70,122,130,16,'#fff'), palo(60,115,285,115), palo(80,103,190,103), cuerda('M276 108 L276 124'), palo(276,92,276,142,8), va('M296 105 Q312 120 296 136'), va('M50 85 L18 85'), t(135,155,'icopor debajo'), t(255,82,'paleta en la liga')),
  [N_SILI, 'Si la lancha va hacia atrás, retuerce la liga para el otro lado.'])

M('Carro con motor y pilas', 1, ['carro con motor', 'carro con pilas', 'carro con helice', 'aerocarro'],
  'Un carrito de palitos que avanza empujado por el aire de una hélice.',
  'La hélice empuja el aire hacia atrás y el aire empuja al carro hacia adelante. Es la acción y reacción de Newton.',
  'Agrégale un alerón de palitos para que parezca de Fórmula 1.',
  ['5 palitos de paleta', '4 tapas de botella', '2 palos de pincho', '1 pitillo', '1 motor de 3 V con hélice', 'Portapilas de 2 AA con interruptor', 'Silicona'],
  ['Pega 2 palitos en paralelo y 2 atravesados para hacer el chasis.',
   'Pega pedazos de pitillo debajo, pasa los palos de pincho y pon las tapas como ruedas.',
   'Pega un pedazo de palito parado en la parte de atrás, como una torre.',
   'Pega el motor encima de la torre, con la hélice hacia atrás y sin que toque nada.',
   'Pega el portapilas en el centro.',
   'Une los 2 cables del portapilas con los 2 del motor y enciende el interruptor.'],
  S(piso(), palo(60,132,250,132), rueda(85,150,18), rueda(225,150,18), palo(225,128,225,92), motor(200,72), helice(250,82,34), caja(110,106,70,20,'#2B3440'), t(145,120,'<tspan fill="#fff">pilas AA</tspan>'), cuerda('M180 112 Q195 105 204 92','#C92A2A',2), cuerda('M180 118 Q202 116 212 92','#16202E',2), va('M55 95 L20 95'), t(215,62,'motor')),
  [N_SILI, 'Si el carro va para atrás, cambia de lugar los dos cables del motor.', 'No metas los dedos en la hélice.'])

M('Brazo extensible tipo tijera', 1, ['tijera', 'brazo extensible', 'garra de palitos', 'pantografo'],
  'Un brazo que se estira al cerrar las manos y alcanza cosas que están lejos.',
  'Cada cruz de palitos funciona como una tijera. Al cerrar la primera se cierran todas, y el brazo se alarga.',
  'Agrega dos cruces más y mide cuánto crece.',
  ['8 palitos de paleta con hueco', '10 tornillos pequeños con tuerca (o palillos y ligas)', '2 tapas para las puntas', 'Pegante'],
  ['Pide a un adulto que abra un hueco en el centro y en las dos puntas de cada palito.',
   'Cruza 2 palitos en X y únelos por el centro con un tornillo, sin apretar mucho.',
   'Haz 4 cruces iguales.',
   'Une las puntas de una cruz con las puntas de la siguiente.',
   'Pega las tapas en las dos puntas del final, para agarrar.',
   'Abre y cierra las dos puntas del comienzo con las manos.'],
  S(*[palo(40+i*60,70,100+i*60,130)+palo(40+i*60,130,100+i*60,70) for i in range(4)], *[bola(70+i*60,100,4,'#5D6975') for i in range(4)], *[bola(40+i*60,y,4,'#5D6975') for i in range(5) for y in (70,130)], va('M22 40 L22 66'), va('M22 162 L22 136'), va('M225 40 L290 40'), t(160,170,'4 cruces unidas por las puntas')),
  ['Los tornillos deben quedar flojos para que los palitos giren.'])

M('Puente de palitos resistente', 2, ['puente', 'puente de palitos', 'triangulos', 'cercha'],
  'Un puente de palitos que aguanta varios libros gracias a los triángulos.',
  'Un cuadrado se deforma al empujarlo, pero un triángulo no. Por eso los puentes reales están llenos de triángulos que reparten el peso.',
  'Ponle libros uno por uno y anota cuántos aguanta antes de doblarse.',
  ['Unos 40 palitos de paleta', 'Pegante blanco o silicona', 'Ligas para sujetar mientras seca'],
  ['Pega 3 palitos en línea, montando un poco las puntas. Haz 4 líneas iguales.',
   'Pon 2 líneas en la mesa, una arriba y otra abajo, y pega palitos en zigzag entre ellas para formar triángulos.',
   'Haz otra pared igual. Sujeta con ligas mientras seca.',
   'Para las 2 paredes y únelas con palitos atravesados abajo: ese es el piso.',
   'Une también la parte de arriba con palitos atravesados.',
   'Deja secar todo un día y apoya el puente entre dos mesas.'],
  S(caja(5,142,45,50,'#B7C3CF'), caja(270,142,45,50,'#B7C3CF'), palo(35,136,285,136), palo(72,66,248,66), *[palo(35+i*62,136,72+i*59,66)+palo(72+i*59,66,97+i*62,136) for i in range(4)], caja(125,44,70,15,'#2F7DE1'), t(160,56,'<tspan fill="#fff">libros</tspan>'), t(160,172,'triángulos en cada pared')))

# ================= CON ARDUINO =================
A('Catapulta de palitos con disparo por botón', 2, ['catapulta con servo', 'catapulta arduino', 'catapulta automatica'],
  'La catapulta de palitos queda armada con un gancho; al presionar el botón cuenta 3, 2, 1 y el servo la suelta.',
  [C('servo', 'Gancho', s='D9'), C('button', 'Disparar', x='D2'), C('buzzer', 'Cuenta', p='D8')],
  SERVO_INC + '''Servo gancho;
const int BOTON = 2, ZUMBADOR = 8;

void setup() {
  gancho.attach(9);
  pinMode(BOTON, INPUT_PULLUP);
  gancho.write(0);              // gancho cerrado: sujeta el palito
}

void loop() {
  if (digitalRead(BOTON) == LOW) {
    for (int i = 0; i < 3; i++) {   // 3, 2, 1...
      tone(ZUMBADOR, 800, 150);
      delay(600);
    }
    tone(ZUMBADOR, 1600, 300);
    gancho.write(90);           // suelta el palito
    delay(1500);
    gancho.write(0);            // vuelve a cerrar para cargar otra vez
  }
}
''', 'La fuerza la ponen las ligas, no el servo. El servo solo es el gancho que sujeta el palito y se quita cuando termina la cuenta.',
  'Agrega un LED rojo que se encienda mientras cuenta.',
  ['Catapulta de palitos y ligas (9 palitos, 5 ligas, 1 tapa)', 'Base de cartón grueso', 'Silicona', 'Bolitas de papel'],
  ['Arma la «Catapulta de palitos y ligas» (está en esta misma categoría).',
   'Pega la catapulta sobre la base de cartón.',
   'Con el servo en 0 grados, ponle el brazo atravesado, como un gancho.',
   'Baja el palito de la catapulta y pega el servo a un lado, de modo que su brazo quede encima del palito y lo sujete.',
   'Carga la bolita y presiona el botón.'],
  S(piso(), caja(30,162,265,8), palo(55,155,250,155), palo(55,150,250,134), *[palo(142,149-i*6,162,149-i*6,5) for i in range(2)], liga(60,152), liga(152,146,16,20), caja(218,120,28,11,'#E8590C'), bola(232,112), servo(246,100), palo(255,100,255,132,5,'#fff'), va('M232 95 Q238 55 280 50'), t(262,186,'servo = gancho'), t(110,125,'palito bajado')),
  ['Usa bolitas de papel y no apuntes a nadie.', N_SILI])

A('Garra de palitos con perilla', 1, ['garra', 'pinza', 'garra robotica', 'gripper'],
  'Dos palitos forman una pinza que se abre y se cierra al girar la perilla.',
  [C('servo', 'Pinza', s='D9'), C('pot', 'Perilla', w='A0')],
  SERVO_INC + '''Servo pinza;

void setup() {
  Serial.begin(9600);
  pinza.attach(9);
}

void loop() {
  int perilla = analogRead(A0);                 // 0 a 1023
  int angulo = map(perilla, 0, 1023, 10, 80);   // 10 = cerrada, 80 = abierta
  pinza.write(angulo);
  Serial.print("Angulo: ");
  Serial.println(angulo);
  delay(20);
}
''', 'La perilla entrega un número de 0 a 1023. Con map() se convierte en un ángulo entre 10 y 80 grados, que es lo que abre la pinza.',
  'Agrega un botón que cierre la garra del todo.',
  ['4 palitos de paleta', '2 ligas', 'Cartón', 'Silicona'],
  ['Pega el servo sobre un pedazo de cartón.',
   'Pega un palito fijo al cartón, al lado del servo: es el dedo que no se mueve.',
   'Con el servo en 10 grados, pega otro palito al brazo del servo, junto al dedo fijo.',
   'Pega medio palito inclinado en cada punta, para que la garra cierre como una pinza.',
   'Enrolla una liga en cada punta: así no se resbalan las cosas.'],
  S(caja(30,75,110,85), servo(75,105), palo(84,105,215,62), palo(110,150,220,150), palo(215,62,265,92), palo(220,150,265,120), liga(256,87,6,8), liga(256,126,6,8), bola(284,106,12,'#E8590C'), va('M190 48 Q205 30 225 40'), t(85,178,'base de cartón'), t(165,172,'dedo fijo')), [N_SILI])

A('Rueda de la fortuna de palitos', 2, ['rueda de la fortuna', 'noria', 'rueda gigante', 'parque de diversiones'],
  'Una rueda de la fortuna que gira con un motor y cambia de velocidad con una perilla.',
  [C('motor', 'Motor de la rueda', p='D6'), C('pot', 'Velocidad', w='A0'), C('led', 'Luz del parque', 'amarillo', a='D12')],
  '''
// Rueda de la fortuna
const int MOTOR = 6, PERILLA = A0, LUZ = 12;

void setup() {
  pinMode(MOTOR, OUTPUT);
  pinMode(LUZ, OUTPUT);
}

void loop() {
  int velocidad = map(analogRead(PERILLA), 0, 1023, 0, 255);
  if (velocidad < 40) velocidad = 0;        // muy poca fuerza: mejor quieto
  analogWrite(MOTOR, velocidad);

  if (velocidad > 0) {                      // si gira, la luz parpadea
    digitalWrite(LUZ, HIGH); delay(200);
    digitalWrite(LUZ, LOW);  delay(200);
  } else {
    digitalWrite(LUZ, LOW);
  }
}
''', 'analogWrite() prende y apaga el motor muy rápido (PWM). Mientras más tiempo está prendido, más rápido gira la rueda.',
  'Pon LED de varios colores y haz que se enciendan por turnos.',
  ['Unos 24 palitos de paleta', '1 palo de pincho (eje)', '6 tapas (sillas)', 'Motorreductor amarillo', '1 liga (correa)', 'Cartón', 'Silicona'],
  ['Pega 3 palitos cruzados por el centro, como una estrella de 6 puntas. Haz 2 iguales.',
   'Une las puntas de cada estrella con palitos cortados, para formar la rueda.',
   'Une las 2 ruedas con 6 pedazos de palito y pasa el palo de pincho por el centro, bien pegado.',
   'Haz 2 soportes en forma de A, pégalos al cartón y apoya el eje encima, que gire libre.',
   'Cuelga una tapa en cada punta con hilo, para que siempre quede derecha.',
   'Pega una tapa grande al eje y otra al motorreductor, y únelas con la liga como correa.'],
  S(piso(182), palo(105,180,150,90), palo(195,180,150,90), *[palo(150,90,150+66*math.cos(math.radians(a)).__round__(3),90+66*round(math.sin(math.radians(a)),3),7) for a in range(0,360,60)], *[palo(round(150+66*math.cos(math.radians(a)),1),round(90+66*math.sin(math.radians(a)),1),round(150+66*math.cos(math.radians(a+60)),1),round(90+66*math.sin(math.radians(a+60)),1),6) for a in range(0,360,60)], *[caja(round(141+66*math.cos(math.radians(a)),1),round(95+66*math.sin(math.radians(a)),1),18,10,['#E8590C','#2F7DE1','#2B8A3E'][a//60%3]) for a in range(0,360,60)], cuerda('M150 80 L262 152 M150 100 L258 170'), bola(150,90,10,'#F4C430'), motor(244,152), bola(258,161,9,'#F4C430'), t(268,140,'motor'), t(212,145,'liga')), [N_MOTOR, N_SILI])

A('Robot caminante de palitos', 2, ['robot caminante', 'robot que camina', 'robot de palitos', 'patas'],
  'Un robot de palitos que camina moviendo sus patas; un botón lo pone a andar y otro toque lo detiene.',
  [C('motor', 'Motor de las patas', p='D6'), C('button', 'Caminar / parar', x='D2'), C('led', 'Ojos', 'verde', a='D13')],
  '''
// Robot caminante
const int BOTON = 2, MOTOR = 6, OJOS = 13;
bool caminando = false;
int anterior = HIGH;

void setup() {
  pinMode(BOTON, INPUT_PULLUP);
  pinMode(MOTOR, OUTPUT);
  pinMode(OJOS, OUTPUT);
}

void loop() {
  int ahora = digitalRead(BOTON);
  if (anterior == HIGH && ahora == LOW) {   // justo cuando se presiona
    caminando = !caminando;
    if (caminando) analogWrite(MOTOR, 180);
    else analogWrite(MOTOR, 0);
    digitalWrite(OJOS, caminando);
    delay(50);
  }
  anterior = ahora;
}
''', 'El motor gira en círculo, pero cada pata está pegada fuera del centro (una manivela). Por eso la pata sube, avanza y baja: da un paso.',
  'Haz que camine 5 segundos y se detenga solo.',
  ['8 palitos de paleta', 'Motorreductor amarillo de doble eje', '2 tapas de botella', '2 tornillos pequeños', 'Bola de icopor (cabeza)', 'Portapilas', 'Silicona'],
  ['Pega una tapa en cada lado del eje del motorreductor.',
   'Abre un huequito cerca del borde de cada tapa, en lados contrarios: uno arriba y el otro abajo.',
   'Atornilla un palito en cada huequito, sin apretar: son las piernas.',
   'Pega un palito acostado en la punta de cada pierna, como un pie ancho.',
   'Pega un arco de liga o alambre al cuerpo para que cada pierna pase por él y no se caiga hacia los lados.',
   'Pega encima el portapilas, la cabeza y dos palitos como brazos.'],
  S(piso(182), palo(135,110,118,176), palo(185,110,202,176), palo(95,177,140,177), palo(182,177,228,177), caja(128,68,64,48,'#F4C430'), bola(160,44,20), bola(153,41,3,'#16202E'), bola(167,41,3,'#16202E'), cuerda('M152 51 Q160 58 168 51','#16202E',2), palo(125,75,100,105,6), palo(195,75,220,105,6), bola(135,108,11,'#E8590C'), bola(185,108,11,'#E8590C'), t(160,97,'motor'), t(236,122,'manivela'), t(262,170,'pie ancho')), [N_MOTOR, N_SILI, 'Si se cae, haz los pies más anchos.'])

A('Carro de hélice con interruptor', 1, ['carro de helice arduino', 'carro ventilador', 'helice'],
  'Un carro de palitos con hélice que arranca suave, como un avión, al mover el interruptor.',
  [C('switch', 'Encendido', x='D2'), C('motor', 'Motor con hélice', p='D6')],
  '''
// Carro de hélice con arranque suave
const int INTERRUPTOR = 2, MOTOR = 6;
int velocidad = 0;

void setup() {
  pinMode(INTERRUPTOR, INPUT_PULLUP);
  pinMode(MOTOR, OUTPUT);
}

void loop() {
  if (digitalRead(INTERRUPTOR) == LOW) {
    if (velocidad < 255) velocidad = velocidad + 5;   // sube poco a poco
  } else {
    velocidad = 0;                                    // apagado
  }
  analogWrite(MOTOR, velocidad);
  delay(30);
}
''', 'La variable velocidad sube de 5 en 5 hasta 255. Así el motor no arranca de golpe y el carro no se voltea.',
  'Haz que al apagar también frene poco a poco.',
  ['5 palitos de paleta', '4 tapas de botella', '2 palos de pincho', '1 pitillo', 'Hélice', 'Portapilas', 'Silicona'],
  ['Arma el chasis con 2 palitos en paralelo y 2 atravesados.',
   'Pega pedazos de pitillo debajo, pasa los palos de pincho y pon las tapas como ruedas.',
   'Pega un pedazo de palito parado atrás y encima el motor con la hélice.',
   'Pon el Arduino en el centro, sujeto con 2 ligas.',
   'Revisa que la hélice no toque nada y enciende.'],
  S(piso(), palo(50,132,265,132), rueda(80,150,18), rueda(240,150,18), palo(240,128,240,90), motor(212,70), helice(262,80,34), caja(105,108,85,18,'#1C7C8C'), t(147,121,'<tspan fill="#fff">Arduino</tspan>'), liga(118,118,4,15), liga(178,118,4,15), va('M50 95 L18 95'), t(147,96,'sujeto con ligas'), t(225,60,'motor')), [N_MOTOR, N_SILI, 'No metas los dedos en la hélice.'])

A('Carro de palitos que frena solo', 2, ['carro que frena', 'formula 1 de palitos', 'freno automatico', 'carro con sensor'],
  'Un carro de carreras de palitos que se detiene y pita cuando tiene algo al frente.',
  [C('sonar', 'Ojos del carro', t='D7', e='D4'), C('motor', 'Motor', p='D6'), C('buzzer', 'Pito', p='D8')],
  '''
// Carro que frena solo
const int TRIG = 7, ECHO = 4, MOTOR = 6, PITO = 8;

long medir() {
  digitalWrite(TRIG, LOW); delayMicroseconds(2);
  digitalWrite(TRIG, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  long cm = pulseIn(ECHO, HIGH) / 58;
  return cm;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT); pinMode(ECHO, INPUT);
  pinMode(MOTOR, OUTPUT);
}

void loop() {
  long d = medir();
  Serial.print(d); Serial.println(" cm");
  if (d < 20) {                 // hay algo cerca: frena
    analogWrite(MOTOR, 0);
    tone(PITO, 1200, 100);
  } else {
    analogWrite(MOTOR, 200);    // camino libre
  }
  delay(100);
}
''', 'El sensor manda un sonido que no oímos y mide cuánto tarda en volver. Si el obstáculo está a menos de 20 cm, el programa apaga el motor.',
  'Haz que vaya más lento entre 20 y 50 cm, antes de frenar.',
  ['8 palitos de paleta', 'Motorreductor amarillo con rueda', '2 ruedas delanteras (tapas)', '1 palo de pincho', '1 pitillo', '2 ligas', 'Portapilas', 'Silicona'],
  ['Pega 3 palitos juntos a lo largo para hacer el cuerpo.',
   'Pega un palito atravesado adelante y otro atrás: son los alerones.',
   'Pon las 2 tapas de adelante con el palo de pincho y el pitillo.',
   'Pega el motorreductor atrás, con su rueda.',
   'Amarra el sensor al frente con una liga, mirando hacia adelante.',
   'Pon el Arduino y las pilas en el centro, bien sujetos.'],
  S(piso(), palo(45,130,265,130,12,'#F4C430'), palo(250,128,250,96), palo(232,94,275,94,8,'#E8590C'), palo(38,146,70,146,7,'#E8590C'), rueda(90,150,18), rueda(230,148,20), caja(120,104,75,18,'#1C7C8C'), t(157,117,'<tspan fill="#fff">Arduino</tspan>'), caja(50,98,14,26,'#2F7DE1'), bola(50,106,6), bola(50,117,6), cuerda('M36 98 Q28 111 36 124','#2B8A3E',2), cuerda('M27 92 Q16 111 27 130','#2B8A3E',2), t(62,86,'sensor'), t(250,82,'alerón')), [N_MOTOR, N_SILI])

A('Puente levadizo de palitos', 1, ['puente levadizo', 'puente que sube', 'castillo'],
  'Un puente de castillo que sube despacio al presionar el botón, espera y vuelve a bajar.',
  [C('servo', 'Puente', s='D9'), C('button', 'Subir', x='D2'), C('led', 'Alto', 'rojo', a='D12'), C('led', 'Siga', 'verde', a='D13')],
  SERVO_INC + '''Servo puente;
const int BOTON = 2, ROJO = 12, VERDE = 13;

void setup() {
  puente.attach(9);
  pinMode(BOTON, INPUT_PULLUP);
  pinMode(ROJO, OUTPUT); pinMode(VERDE, OUTPUT);
  puente.write(0);               // puente abajo
  digitalWrite(VERDE, HIGH);
}

void loop() {
  if (digitalRead(BOTON) == LOW) {
    digitalWrite(VERDE, LOW); digitalWrite(ROJO, HIGH);           // carros: alto
    for (int a = 0; a <= 80; a++) { puente.write(a); delay(20); }  // sube
    delay(3000);                                                  // pasa el barco
    for (int a = 80; a >= 0; a--) { puente.write(a); delay(20); }  // baja
    digitalWrite(ROJO, LOW); digitalWrite(VERDE, HIGH);           // carros: siga
  }
}
''', 'El servo sube de grado en grado con un for. La pausa de 20 milisegundos en cada grado hace que el movimiento sea lento y suave.',
  'Haz que suene una campana mientras el puente se mueve.',
  ['Unos 16 palitos de paleta', 'Hilo', 'Cartón', 'Cinta (bisagra)', 'Silicona'],
  ['Pon 6 palitos juntos y pega 2 atravesados: es la tabla del puente.',
   'Haz 2 torres con 4 palitos cada una y pégalas al cartón.',
   'Une la tabla al pie de las torres con cinta, para que suba y baje como una puerta.',
   'Pega el servo arriba, entre las torres, y un palito a su brazo.',
   'Amarra un hilo desde ese palito hasta la punta de la tabla. Debe quedar templado con el puente abajo.'],
  S(piso(178), '<rect x="125" y="170" width="150" height="30" fill="#CFE8F7"/>', caja(20,150,105,28,'#C7CED6'), caja(275,150,40,28,'#C7CED6'), palo(100,148,100,50), palo(80,148,80,50), palo(74,50,106,50), servo(78,24), palo(87,24,150,20,7), cuerda('M150 20 L225 82','#16202E',2), palo(108,146,228,84,10), va('M250 125 Q250 95 238 82'), t(200,45,'hilo'), t(182,140,'tabla'), t(142,196,'río','start')), [N_SILI])

A('Carrusel musical de palitos', 2, ['carrusel', 'tiovivo', 'caballitos', 'caja de musica'],
  'Un carrusel que gira y toca una melodía cuando presionas el botón.',
  [C('motor', 'Motor del carrusel', p='D6'), C('button', 'Empezar', x='D2'), C('buzzer', 'Música', p='D8')],
  '''
// Carrusel musical
const int BOTON = 2, MOTOR = 6, ZUMBADOR = 8;
int notas[8]    = {523, 659, 784, 659, 698, 587, 523, 784};   // Do Mi Sol Mi Fa Re Do Sol
int duracion[8] = {250, 250, 400, 250, 250, 250, 400, 400};

void setup() {
  pinMode(BOTON, INPUT_PULLUP);
  pinMode(MOTOR, OUTPUT);
}

void loop() {
  if (digitalRead(BOTON) == LOW) {
    analogWrite(MOTOR, 130);                 // gira despacio
    for (int vez = 0; vez < 3; vez++) {      // repite la melodía 3 veces
      for (int i = 0; i < 8; i++) {
        tone(ZUMBADOR, notas[i], duracion[i]);
        delay(duracion[i] + 50);
      }
    }
    analogWrite(MOTOR, 0);                   // se acabó la vuelta
  }
}
''', 'Las notas y su duración están en dos listas (arreglos). El programa las recorre una por una mientras el motor sigue girando.',
  'Cambia los números de la lista para inventar tu propia melodía.',
  ['14 palitos de paleta', 'Motorreductor amarillo', '2 círculos de cartón', 'Figuras de papel (caballitos)', 'Silicona'],
  ['Corta 2 círculos de cartón de unos 12 cm.',
   'Pega 6 palitos parados entre los 2 círculos, como columnas.',
   'Pega una figura de papel en cada palito.',
   'Pega palitos en forma de cono arriba, para el techo.',
   'Pega el motorreductor en una caja, con el eje hacia arriba.',
   'Pega el centro del círculo de abajo al eje del motor.'],
  S(piso(188), caja(115,158,90,28,'#C7CED6'), '<rect x="156" y="146" width="8" height="14" fill="#5D6975"/>', '<ellipse cx="160" cy="142" rx="85" ry="13" fill="#D9B98C" stroke="#7A6240"/>', *[palo(x,138,x,66,7) for x in (90,137,183,230)], '<ellipse cx="160" cy="62" rx="85" ry="13" fill="#D9B98C" stroke="#7A6240"/>', *[palo(x,60,160,18,6,c) for x,c in ((90,'#E8590C'),(137,'#F4C430'),(183,'#E8590C'),(230,'#F4C430'))], *[f'<text x="{x}" y="112" text-anchor="middle" font-size="26">🐎</text>' for x in (90,137,183,230)], va('M262 135 Q285 150 255 164'), t(160,177,'motor')), [N_MOTOR, N_SILI])

A('Monstruo come papelitos', 1, ['monstruo', 'boca que se abre', 'come monedas', 'caneca monstruo'],
  'Un monstruo de palitos que abre la boca cuando le acercas la mano con un papelito.',
  [C('sonar', 'Nariz (sensor)', t='D7', e='D6'), C('servo', 'Boca', s='D9'), C('buzzer', 'Ñam ñam', p='D8')],
  SERVO_INC + '''Servo boca;
const int TRIG = 7, ECHO = 6, ZUMBADOR = 8;

long medir() {
  digitalWrite(TRIG, LOW); delayMicroseconds(2);
  digitalWrite(TRIG, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  long cm = pulseIn(ECHO, HIGH) / 58;
  return cm;
}

void setup() {
  boca.attach(9);
  pinMode(TRIG, OUTPUT); pinMode(ECHO, INPUT);
  boca.write(0);              // boca cerrada
}

void loop() {
  if (medir() < 15) {         // hay comida cerca
    boca.write(70);           // abre
    delay(2000);
    for (int i = 0; i < 3; i++) {   // mastica: ñam ñam ñam
      boca.write(0);  tone(ZUMBADOR, 200, 100); delay(200);
      boca.write(25); delay(200);
    }
    boca.write(0);
  }
  delay(100);
}
''', 'El sensor mide la distancia todo el tiempo. Cuando la mano está a menos de 15 cm, el servo levanta la tapa y luego la mueve como si masticara.',
  'Cuenta cuántos papelitos se comió y muéstralo en el monitor serie.',
  ['Caja pequeña de cartón', 'Unos 12 palitos de paleta de colores', '2 ojos de papel', 'Cinta (bisagra)', 'Silicona'],
  ['Forra el frente de la caja con palitos de colores.',
   'Haz la tapa con palitos juntos y únela por detrás con cinta, como bisagra.',
   'Pega dientes de cartulina en el borde de la tapa.',
   'Pega el servo dentro de la caja, con un pedazo de palito en su brazo que empuje la tapa hacia arriba.',
   'Abre 2 huecos al frente para el sensor: será la nariz. Pega los ojos encima de la tapa.'],
  S(piso(185), caja(95,95,130,90,'#74B816'), *[palo(105+i*22,104,105+i*22,176,10,['#8CE04A','#5C940D'][i%2]) for i in range(6)], palo(92,88,222,42,12,'#5C940D'), *[f'<path d="M{118+i*24} {86-i*8.5} l14 -5 l-3 15z" fill="#fff" stroke="#5D6975"/>' for i in range(4)], bola(145,48,13), bola(178,36,13), bola(142,49,5,'#16202E'), bola(175,37,5,'#16202E'), bola(145,135,13,'#AEB8C2'), bola(177,135,13,'#AEB8C2'), va('M248 70 Q254 45 238 30'), t(161,165,'<tspan fill="#fff">sensor</tspan>'), caja(28,60,32,24,'#fff'), va('M62 74 L86 86'), t(44,54,'papelito')), [N_SILI])

A('Ascensor de palitos', 3, ['ascensor', 'elevador', 'motor paso a paso', 'torre'],
  'Una torre de palitos con una cabina que sube y baja con dos botones.',
  [C('stepper', 'Motor paso a paso', a='D8', b='D9', c='D10', d='D11'), C('button', 'Subir', x='D2'), C('button', 'Bajar', x='D3')],
  '''#include <Stepper.h>
Stepper motor(2048, 8, 10, 9, 11);   // 2048 pasos = una vuelta
const int SUBIR = 2, BAJAR = 3;
int piso = 1;

void setup() {
  Serial.begin(9600);
  motor.setSpeed(12);                // vueltas por minuto
  pinMode(SUBIR, INPUT_PULLUP);
  pinMode(BAJAR, INPUT_PULLUP);
  Serial.println("Piso 1");
}

void loop() {
  if (digitalRead(SUBIR) == LOW && piso < 3) {
    motor.step(1024);                // media vuelta: sube un piso
    piso++;
    Serial.print("Piso "); Serial.println(piso);
  }
  if (digitalRead(BAJAR) == LOW && piso > 1) {
    motor.step(-1024);               // media vuelta al revés: baja un piso
    piso--;
    Serial.print("Piso "); Serial.println(piso);
  }
}
''', 'El motor paso a paso gira una cantidad exacta. Media vuelta del carrete enrolla siempre el mismo hilo, así que la cabina para en cada piso.',
  'Agrega un tercer botón que lleve la cabina directo al piso 1.',
  ['Unos 24 palitos de paleta', 'Caja de fósforos (cabina)', 'Hilo', 'Carrete o tapa', 'Cartón', 'Silicona'],
  ['Haz 4 columnas de 2 palitos unidos y pégalas paradas en el cartón, formando un cuadrado.',
   'Une las columnas con palitos atravesados en cada piso.',
   'Mete la caja de fósforos adentro: debe subir y bajar sin rozar.',
   'Pega el motor arriba, con el carrete en su eje.',
   'Amarra el hilo a la cabina y al carrete, y enrolla hasta que quede templado con la cabina abajo.',
   'Mide cuánto sube con media vuelta y pon los pisos a esa altura.'],
  S(piso(188), palo(110,186,110,40), palo(210,186,210,40), *[palo(110,y,210,y,6) for y in (42,90,138,182)], caja(148,14,40,20,'#AEB8C2'), bola(160,42,10,'#F4C430'), cuerda('M160 50 L160 100','#16202E',2), caja(136,100,48,36,'#E8590C'), t(160,122,'<tspan fill="#fff">cabina</tspan>'), va('M245 130 L245 95'), va('M262 95 L262 130'), t(200,28,'motor y carrete','start'), t(80,170,'piso 1'), t(80,122,'piso 2'), t(80,74,'piso 3')), [N_SILI, 'El motor 28BYJ-48 se conecta con su placa ULN2003.'])

A('Bicho vibrador de palitos', 1, ['bicho vibrador', 'insecto robot', 'bristlebot', 'robot que vibra'],
  'Un insecto de palitos que corre por la mesa dando saltitos con un motor de vibración.',
  [C('vibmotor', 'Motor de vibración', s='D5'), C('switch', 'Encendido', x='D2'), C('led', 'Ojo izquierdo', 'rojo', a='D12'), C('led', 'Ojo derecho', 'rojo', a='D13')],
  '''
// Bicho vibrador: corre un momento y descansa
const int VIBRA = 5, INTERRUPTOR = 2;

void ojos(int estado) {
  digitalWrite(12, estado);
  digitalWrite(13, estado);
}

void setup() {
  pinMode(VIBRA, OUTPUT);
  pinMode(INTERRUPTOR, INPUT_PULLUP);
  pinMode(12, OUTPUT); pinMode(13, OUTPUT);
}

void loop() {
  if (digitalRead(INTERRUPTOR) == LOW) {
    ojos(HIGH);
    analogWrite(VIBRA, 220);    // corre
    delay(1500);
    ojos(LOW);
    analogWrite(VIBRA, 0);      // descansa
    delay(700);
  } else {
    ojos(LOW);
    analogWrite(VIBRA, 0);
  }
}
''', 'El motor tiene un peso que no está centrado. Al girar, todo el bicho tiembla, y como las patas están inclinadas, cada saltito lo lleva hacia adelante.',
  'Haz que corra un tiempo diferente cada vez con random().',
  ['3 palitos de paleta', '6 limpiapipas o alambres (patas)', '1 liga', 'Cinta', 'Silicona'],
  ['Pega los 3 palitos uno encima del otro para hacer el cuerpo.',
   'Pega 3 patas a cada lado y dóblalas un poco hacia atrás, todas igual.',
   'Sujeta el motor de vibración en el centro con la liga.',
   'Pega los 2 LED al frente, como ojos.',
   'Usa cables largos y delgados hasta el Arduino, para que el bicho se mueva libre.'],
  S(piso(), palo(70,118,250,118,14,'#F4C430'), *[cuerda(f'M{x} 124 Q{x-4} 145 {x+16} 168','#2B3440',4) for x in (105,155,205)], caja(145,92,34,20,'#AEB8C2',9), liga(162,108,8,22), bola(72,108,8,'#E03131'), cuerda('M70 100 Q55 80 45 82','#2B3440',2), cuerda('M250 118 Q285 110 300 80','#C92A2A',2), cuerda('M250 122 Q292 120 308 84','#16202E',2), va('M60 60 L22 60'), t(162,78,'motor de vibración'), t(110,190,'patas inclinadas hacia atrás')), ['Conecta el motor de vibración con su módulo o con un transistor.', N_SILI])

A('Máquina de dibujar con dos servos', 3, ['maquina de dibujar', 'robot que dibuja', 'espirografo', 'dibujo automatico'],
  'Dos brazos de palitos mueven un marcador y hacen figuras curvas en una hoja.',
  [C('servo', 'Brazo izquierdo', s='D9'), C('servo', 'Brazo derecho', s='D10'), C('button', 'Dibujar', x='D2'), C('supply', 'Fuente 5 V para servos')],
  SERVO_INC + '''Servo izquierdo;
Servo derecho;

void setup() {
  izquierdo.attach(9);
  derecho.attach(10);
  pinMode(2, INPUT_PULLUP);
  izquierdo.write(90);
  derecho.write(90);
}

void loop() {
  if (digitalRead(2) == LOW) {
    for (int paso = 0; paso < 360; paso++) {
      float r = paso * 3.1416 / 180.0;        // grados a radianes
      int a = 90 + 30 * sin(r * 2);           // el izquierdo va y vuelve 2 veces
      int b = 90 + 30 * sin(r * 3);           // el derecho, 3 veces
      izquierdo.write(a);
      derecho.write(b);
      delay(20);
    }
    izquierdo.write(90);
    derecho.write(90);
  }
}
''', 'sin() da números que suben y bajan suavemente entre -1 y 1. Como cada servo va a un ritmo distinto, el marcador hace una figura llena de curvas.',
  'Cambia el 2 y el 3 por otros números y mira qué dibujo sale.',
  ['4 palitos de paleta', '3 tornillos pequeños con tuerca', '1 marcador', '1 liga', 'Cartón y hojas', 'Silicona'],
  ['Pega los 2 servos al cartón, separados unos 8 cm, con el eje hacia arriba.',
   'Con los servos en 90 grados, pega un palito al brazo de cada uno, apuntando hacia la hoja.',
   'Une otro palito a la punta de cada uno con un tornillo flojo.',
   'Une las puntas de esos 2 palitos entre sí con el tercer tornillo.',
   'Amarra el marcador en esa unión con la liga, tocando apenas la hoja.'],
  S(caja(20,140,280,45), caja(60,8,200,95,'#fff'), servo(92,148), servo(194,148), palo(101,148,72,92), palo(203,148,248,92), palo(72,92,160,52), palo(248,92,160,52), *[bola(x,y,4,'#5D6975') for x,y in ((72,92),(248,92))], bola(160,52,9,'#2B8A3E'), cuerda('M95 40 Q125 5 150 40 T205 38 Q225 20 235 45','#2B8A3E',2), t(160,90,'marcador'), t(160,196,'vista desde arriba')), [N_2S, N_SILI])

A('Laberinto de canica con joystick', 3, ['laberinto de palitos', 'canica', 'juego de equilibrio', 'laberinto joystick'],
  'Un laberinto de palitos que se inclina con el joystick para llevar la canica hasta la meta.',
  [C('joystick', 'Joystick', x='A0', y='A1', s='D2'), C('servo', 'Inclina a los lados', s='D9'), C('servo', 'Inclina adelante', s='D10'), C('supply', 'Fuente 5 V para servos')],
  SERVO_INC + '''Servo lados;
Servo frente;

void setup() {
  lados.attach(9);
  frente.attach(10);
}

void loop() {
  int x = analogRead(A0);
  int y = analogRead(A1);
  lados.write(map(x, 0, 1023, 75, 105));    // solo 15 grados a cada lado
  frente.write(map(y, 0, 1023, 75, 105));
  delay(20);
}
''', 'El joystick son dos perillas: una para cada dirección. El rango es pequeño (75 a 105 grados) para que la mesa se incline poco y la canica no salga volando.',
  'Agrega un cronómetro que empiece al presionar el joystick.',
  ['Unos 20 palitos de paleta', 'Tapa de caja de zapatos', '1 canica', '1 vaso de cartón', 'Hilo', 'Silicona'],
  ['Pega palitos parados de canto dentro de la tapa de la caja: son las paredes del laberinto.',
   'Marca la salida y la meta, y revisa que la canica pase por el camino.',
   'Pega una media bola o una canica grande encima del vaso y apoya ahí el centro de la tapa, para que se incline.',
   'Pega un servo a un lado y otro al frente, sobre la base.',
   'Une el brazo de cada servo con el borde de la tapa usando un pedazo de palito y un hilo corto.'],
  S(caja(35,15,250,135,'#F1E2C6'), palo(80,20,80,105,7), palo(125,60,125,145,7), palo(125,60,185,60,7), palo(185,60,185,105,7), palo(235,20,235,100,7), palo(185,105,205,105,7), bola(56,36,9,'#2F7DE1'), cuerda('M56 48 L56 124 L102 124 L102 40 L212 40 L212 82','#2B8A3E',2), '<circle cx="262" cy="128" r="11" fill="#2B3440"/>', t(262,108,'meta'), servo(60,162), servo(222,162), t(158,170,'vista desde'), t(158,185,'arriba'), t(38,182,'servo'), t(290,182,'servo')), [N_2S, N_SILI])

A('Fútbol de palitos con portero robot', 2, ['futbol', 'portero', 'arquero', 'porteria', 'contador de goles'],
  'Un arco de palitos con un portero que se mueve al azar; el sensor cuenta los goles.',
  [C('servo', 'Portero', s='D9'), C('obstaculo', 'Sensor de gol', o='D2'), C('buzzer', '¡Gol!', p='D8'), C('led', 'Luz de gol', 'verde', a='D13')],
  SERVO_INC + '''Servo portero;
int goles = 0;
unsigned long ultimo = 0;

void setup() {
  Serial.begin(9600);
  portero.attach(9);
  pinMode(2, INPUT);
  pinMode(13, OUTPUT);
}

void loop() {
  if (millis() - ultimo > 600) {        // cada 0.6 s se mueve a otro lado
    portero.write(random(40, 141));
    ultimo = millis();
  }
  if (digitalRead(2) == LOW) {          // la bola pasó por el sensor
    goles++;
    Serial.print("GOL numero "); Serial.println(goles);
    digitalWrite(13, HIGH);
    tone(8, 1000, 200); delay(250);
    tone(8, 1500, 400); delay(800);
    digitalWrite(13, LOW);
  }
}
''', 'random() elige un ángulo al azar, por eso nadie sabe para dónde va el portero. Al usar millis() y no un delay largo, el sensor sigue atento a la bola.',
  'Haz que el portero sea más rápido cada vez que le hacen un gol.',
  ['Unos 12 palitos de paleta', 'Malla o tul', 'Cartón (cancha)', 'Bola de icopor pequeña', 'Muñeco de cartulina', 'Silicona'],
  ['Haz el arco con palitos: 2 parados y 2 acostados arriba. Pégalo a la cancha de cartón.',
   'Pega la malla por detrás.',
   'Pega el servo detrás del arco, abajo en el centro.',
   'Pega un palito al brazo del servo y el muñeco encima: ese es el portero.',
   'Pon el sensor de obstáculos dentro del arco, mirando de lado a lado, para que vea pasar la bola.'],
  S(piso(182), '<g stroke="#C3CCD6">'+''.join(f'<path d="M{x} 45V175"/>' for x in range(70,260,15))+''.join(f'<path d="M62 {y}H258"/>' for y in range(55,175,15))+'</g>', palo(60,178,60,42), palo(260,178,260,42), palo(60,42,160,42), palo(160,42,260,42), servo(151,152), palo(160,152,140,95), bola(135,72,13,'#F2C9A1'), caja(118,86,36,34,'#E8590C',6), t(136,108,'<tspan fill="#fff">1</tspan>'), va('M112 80 Q98 88 94 104'), va('M165 72 Q185 78 192 94'), bola(292,168,10), caja(236,150,16,22,'#2F7DE1'), t(222,144,'sensor'), t(160,28,'arco de palitos')), [N_SILI])
