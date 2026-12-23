# Carro de 4 motores controlado por Bluetooth desde el celular. Idea: video de DIY Electrix en Facebook.
from p_base import *
from p13_palitos import S, caja, t, N_SILI
from p15_carro4x4 import llanta

def arco(d): return f'<path d="{d}" fill="none" stroke="#1D5FBF" stroke-width="3" stroke-linecap="round"/>'
def b(x, y, s): return f'<circle cx="{x}" cy="{y}" r="8" fill="#2F7DE1"/><text x="{x}" y="{y+3.5}" text-anchor="middle" font-size="10" fill="#fff">{s}</text>'
def p10(x, y, s, c='#16202E'): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="10" fill="{c}">{s}</text>'

P('Carro controlado por Bluetooth desde el celular', 'Robótica y vehículos', 3,
  ['carro bluetooth', 'carro a control remoto', 'carro con celular', 'carro hc-05', 'bluetooth car', 'rc car', 'control desde el celular', 'carro 4 motores bluetooth'],
  'Un carro de 4 motores que manejas con el celular: cada botón de la app envía una letra por Bluetooth y el carro avanza, retrocede, gira o cambia de velocidad.',
  [C('hc05', 'Bluetooth HC-05', t='D10', r='D11'),
   C('l298n', 'Motores izquierdos', e='D5', a='D7', b='D8'), C('l298n', 'Motores derechos', e='D6', a='D4', b='D2')],
  '''#include <SoftwareSerial.h>
SoftwareSerial bt(10, 11);               // TXD del HC-05 en D10, RXD en D11

const int ENA = 5, IN1 = 7, IN2 = 8;     // los 2 motores izquierdos
const int ENB = 6, IN3 = 4, IN4 = 2;     // los 2 motores derechos

int velocidad = 180;                     // de 0 a 255
int izq = 0, der = 0;                    // 1 adelante, -1 atrás, 0 quieto

void aplicar() {
  digitalWrite(IN1, izq > 0 ? HIGH : LOW);
  digitalWrite(IN2, izq < 0 ? HIGH : LOW);
  digitalWrite(IN3, der > 0 ? HIGH : LOW);
  digitalWrite(IN4, der < 0 ? HIGH : LOW);
  analogWrite(ENA, izq == 0 ? 0 : velocidad);
  analogWrite(ENB, der == 0 ? 0 : velocidad);
}

void mover(int i, int d) {
  izq = i;
  der = d;
  aplicar();
}

void setup() {
  Serial.begin(9600);
  bt.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  mover(0, 0);
  bt.println("Carro listo: F B L R S y 1 a 9");
}

void loop() {
  if (bt.available()) {
    char letra = bt.read();

    if (letra == 'F') mover(1, 1);       // Forward: adelante
    if (letra == 'B') mover(-1, -1);     // Back: atrás
    if (letra == 'L') mover(-1, 1);      // Left: gira a la izquierda
    if (letra == 'R') mover(1, -1);      // Right: gira a la derecha
    if (letra == 'S') mover(0, 0);       // Stop: quieto

    if (letra >= '1' && letra <= '9') {  // velocidad del 1 al 9
      velocidad = map(letra - '0', 1, 9, 100, 255);
      aplicar();
      Serial.print("Velocidad: "); Serial.println(velocidad);
    }
  }
}
''',
  'La app envía una letra cada vez que tocas un botón: F adelante, B atrás, L izquierda, R derecha y S parar. El HC-05 la recibe por radio y se la pasa al Arduino, que decide hacia dónde gira cada par de motores. Para girar, las ruedas de un lado van hacia adelante y las del otro hacia atrás. Los números del 1 al 9 cambian la velocidad con analogWrite.',
  'Haz un freno de seguridad: guarda millis() cada vez que llega una letra y, si pasa 1 segundo sin recibir ninguna, detén el carro. Úsalo con una app que repita la letra mientras mantienes el botón.',
  notas=['En el simulador: presiona Ejecutar, toca el módulo HC-05 y usa los botones F, B, L, R y S como si fueran el celular.',
         'Sirve con celulares Android. El HC-05 no funciona con iPhone: para iPhone se usa un módulo BLE como el HM-10.',
         'En Android: empareja el HC-05 en los ajustes de Bluetooth (la clave suele ser 1234 o 0000) y después conéctalo desde una app de control para carros con Arduino o desde «Serial Bluetooth Terminal». Configura los botones con las letras F, B, L, R y S.',
         'El RXD del HC-05 trabaja a 3,3 V: pon una resistencia de 1 kΩ entre D11 y RXD, y una de 2 kΩ entre RXD y GND.',
         'En la vida real es UN solo L298N para los 4 motores: los 2 izquierdos juntos en OUT1 y OUT2, y los 2 derechos juntos en OUT3 y OUT4. Quita los puentes (jumpers) de ENA y ENB.',
         'El cable de +5V del L298N solo va en el simulador. En el carro real no lo conectes al 5V del Arduino, porque el módulo ya fabrica sus propios 5 V.',
         'Si pierdes la conexión, el carro sigue con la última orden. Pruébalo primero con las ruedas en el aire y a velocidad baja, lejos de escaleras.',
         'Las pilas 18650 son delicadas: usa pilas con protección, nunca unas el + con el −, y cárgalas solo con su cargador. Pide ayuda al docente.', N_SILI],
  extra=['4 motores TT con reductora y sus 4 ruedas', '1 módulo L298N (maneja los 4 motores)', '1 resistencia de 1 kΩ y 1 de 2 kΩ', '2 pilas 18650 con protección y su portapilas en serie (7,4 V)', 'Interruptor',
         'Chasis: MDF, acrílico o cartón grueso de unos 20 × 12 cm', 'Celular Android con una app de control Bluetooth', 'Tornillos o silicona'])
PROJ[-1].update(
  pasos=['Suelda un cable rojo y uno negro a cada motor. Pide ayuda al docente con el cautín.',
         'Pega los 4 motores debajo del chasis, uno en cada esquina y bien derechos, y ponles las ruedas.',
         'Une rojo con rojo y negro con negro los 2 motores de la izquierda. Haz lo mismo con los 2 de la derecha.',
         'Fija encima el portapilas, el Arduino, el L298N y una mini protoboard con el HC-05. Deja el HC-05 lejos de los motores.',
         'Conecta los motores izquierdos a OUT1 y OUT2, y los derechos a OUT3 y OUT4.',
         'Con el interruptor apagado, lleva el + de las pilas (pasando por el interruptor) al borne de 12 V del L298N y al pin VIN del Arduino. El − va al GND del L298N y al GND del Arduino.',
         'Conecta ENA, IN1, IN2, ENB, IN3 e IN4 y el HC-05 como muestra el circuito, con las 2 resistencias en el RXD.',
         'Carga el código con las pilas apagadas y desconecta el USB. Levanta el carro, enciéndelo y conecta el celular.',
         'Prueba cada botón con las ruedas en el aire. Si una rueda gira al revés, cambia de lugar los dos cables de ese motor. Después ponlo en el piso.'],
  dibujo=S(llanta(24,31), llanta(114,31), llanta(24,150), llanta(114,150), caja(16,57,152,84,'#C79A63',5),
           caja(23,68,32,62,'#2B3440'), caja(27,72,10,54,'#D6336C'), caja(41,72,10,54,'#D6336C'),
           caja(63,64,54,34,'#0B7CB5'), p10(90,85,'Arduino','#fff'), caja(63,104,36,32,'#C62828'), caja(71,110,16,20,'#1D1F23',1), p10(116,124,'L298N'),
           caja(130,72,28,40,'#1F4F8A'), p10(144,95,'HC-05','#fff').replace('font-size="10"','font-size="8"'),
           arco('M176 86 Q182 95 176 104'), arco('M185 79 Q195 95 185 111'), arco('M194 72 Q208 95 194 118'),
           caja(226,40,66,116,'#16202E',9), caja(231,50,56,96,'#EAF2FB',3), b(259,70,'F'), b(241,92,'L'), b(259,92,'S'), b(277,92,'R'), b(259,114,'B'), p10(259,137,'1 a 9'),
           t(90,20,'4 motores con ruedas'), t(259,28,'celular'), t(195,60,'Bluetooth').replace('<text','<text font-size="10"')))
