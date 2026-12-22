# Robot de 2 ruedas que se equilibra solo (MPU6050 + L298N). Idea: reel de Qubiko en Facebook.
from p_base import *
from p13_palitos import S, rueda, caja, t, va, piso, N_SILI

P('Robot equilibrista de 2 ruedas', 'Robótica y vehículos', 3,
  ['robot equilibrista', 'robot de 2 ruedas', 'robot que se equilibra', 'equilibrio', 'segway', 'mpu6050', 'pid', 'autobalanceado'],
  'Un robot que se queda parado en solo 2 ruedas: el sensor MPU6050 mide cuánto se inclina y los motores lo corrigen 100 veces por segundo.',
  [C('mpu6050', 'Sensor de inclinación'), C('l298n', 'Motor izquierdo', e='D5', a='D7', b='D8'), C('l298n', 'Motor derecho', e='D6', a='D9', b='D10')],
  '''#include <Wire.h>
#include <MPU6050_light.h>
MPU6050 mpu(Wire);                       // SDA en A4 y SCL en A5

const int ENA = 5, IN1 = 7, IN2 = 8;     // motor izquierdo
const int ENB = 6, IN3 = 9, IN4 = 10;    // motor derecho

// Ajustes del equilibrio: cambia uno a la vez
float Kp = 20;     // fuerza según cuánto se inclina
float Ki = 200;    // corrige lo que falta con el tiempo
float Kd = 0.4;    // frena según qué tan rápido cae
int MINIMO = 45;   // con menos que esto el motor no arranca

float meta = 0;    // punto de equilibrio: se ajusta solo
float suma = 0;
bool caido = false;
int vueltas = 0;

void mover(int v) {                      // v de -255 (atrás) a 255 (adelante)
  digitalWrite(IN1, v > 0 ? HIGH : LOW);
  digitalWrite(IN2, v < 0 ? HIGH : LOW);
  digitalWrite(IN3, v > 0 ? HIGH : LOW);
  digitalWrite(IN4, v < 0 ? HIGH : LOW);
  analogWrite(ENA, abs(v));
  analogWrite(ENB, abs(v));
}

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  Wire.begin();
  if (mpu.begin() != 0) Serial.println("No encuentro el MPU6050");
  Serial.println("Sostenlo derecho y quieto...");
  delay(1000);
  mpu.calcOffsets();                     // esta posición será 0 grados
  Serial.println("Listo, sueltalo");
}

void loop() {
  mpu.update();
  float angulo = mpu.getAngleX();        // cuánto está inclinado
  float giro = mpu.getGyroX();           // qué tan rápido se cae

  if (abs(angulo) > 45) caido = true;    // se cayó: apaga los motores
  if (caido) {
    mover(0);
    if (abs(angulo) < 5) { caido = false; suma = 0; meta = 0; }
    delay(10);
    return;
  }

  float error = angulo - meta;
  suma = constrain(suma + Ki * error * 0.01, -100, 100);
  float v = Kp * error + suma + Kd * giro;

  if (v > 5) meta = meta - 0.04;         // si siempre avanza, se recuesta hacia atrás
  if (v < -5) meta = meta + 0.04;
  meta = constrain(meta, -5, 5);

  int fuerza = v;                        // sin decimales
  int velocidad = 0;
  if (fuerza > 0) velocidad = min(255, fuerza + MINIMO);
  if (fuerza < 0) velocidad = max(-255, fuerza - MINIMO);
  mover(velocidad);

  vueltas++;
  if (vueltas >= 30) {                   // muestra datos unas 3 veces por segundo
    vueltas = 0;
    Serial.print("Angulo: "); Serial.print(angulo, 1);
    Serial.print("  Motor: "); Serial.println(velocidad);
  }
  delay(10);                             // unas 100 correcciones por segundo
}
''',
  'Es como sostener una escoba parada en la mano: si se va hacia adelante, mueves la mano hacia adelante. El MPU6050 dice cuánto está inclinado el robot y qué tan rápido cae; el Arduino calcula la corrección y el L298N les da la fuerza a los motores. Esto se llama control PID.',
  'Pon Ki en 0, empuja un poco el robot y cuenta cuántos segundos dura parado. Después vuelve Ki a 200 y sube Kd a 4: corrige demasiado fuerte y se voltea.',
  notas=['En el simulador: presiona Ejecutar y mueve la barra «Inclinación» del MPU6050 para empujar el robot. Si se cae, lleva la barra a 0 para levantarlo.',
         'En la vida real es UN solo L298N con los dos motores: el izquierdo usa ENA, IN1 e IN2; el derecho usa ENB, IN3 e IN4. Quita los puentes (jumpers) de ENA y ENB.',
         'Instala la librería MPU6050_light desde el gestor de librerías del Arduino IDE.',
         'Si al inclinarse corre hacia el lado contrario, cambia de lugar los dos cables de ese motor.',
         'Cada robot pesa distinto: los valores Kp, Ki, Kd y MINIMO son un punto de partida y hay que ajustarlos en el robot real.',
         'Las pilas 18650 son delicadas: usa pilas con protección, nunca unas el + con el −, y cárgalas solo con su cargador. Pide ayuda al docente.', N_SILI],
  extra=['2 motores TT con reductora 1:48 y sus ruedas', '1 módulo L298N (maneja los 2 motores)', '2 pilas 18650 con protección y su portapilas en serie (7,4 V)', 'Interruptor', 'Chasis: acrílico, MDF o cartón grueso', 'Tornillos o silicona'])
PROJ[-1].update(
  pasos=['Fija los 2 motores TT debajo del chasis, uno a cada lado y bien alineados, y ponles las ruedas.',
         'Pega el L298N y el Arduino sobre el chasis, centrados entre las ruedas.',
         'Pega el MPU6050 acostado, bien firme y cerca del eje. La flecha X de la placa debe ir paralela al eje de las ruedas.',
         'Pon el portapilas centrado en la parte de arriba. Con las ruedas en el piso, el robot debe pesar igual adelante y atrás.',
         'Conecta un motor a OUT1 y OUT2 y el otro a OUT3 y OUT4 del L298N.',
         'Con el interruptor apagado, lleva el + de las pilas (pasando por el interruptor) al borne de 12 V del L298N y al pin VIN del Arduino. El − va al GND del L298N y al GND del Arduino.',
         'Conecta ENA, IN1, IN2, ENB, IN3 e IN4 y los 4 cables del MPU6050 como muestra el circuito.',
         'Carga el código con las pilas apagadas. Después desconecta el USB, enciende el robot, sostenlo derecho y quieto 3 segundos y suéltalo.'],
  dibujo=S(piso(176), '<g transform="rotate(8 150 152)">', caja(108,118,84,9,'#2F7DE1'), caja(108,76,84,9,'#2F7DE1'),
           caja(113,85,5,33,'#8A97A5',1), caja(182,85,5,33,'#8A97A5',1), caja(122,56,56,20,'#2B8A3E'), caja(124,60,24,12,'#7BD88F'), caja(151,60,24,12,'#7BD88F'),
           caja(124,104,34,14,'#0B8A8F'), caja(163,102,14,16,'#C62828'), caja(140,127,20,8,'#1F4FB5'), '</g>', rueda(150,152,24),
           '<path d="M150 150 L150 34" stroke="#D6336C" stroke-width="2" stroke-dasharray="4 4"/>', va('M186 164 L228 164'),
           t(222,60,'pilas','start'), t(222,98,'Arduino','start'), t(222,114,'y L298N','start'), t(60,130,'MPU6050'), '<path d="M88 127 L134 130" stroke="#5D6975" stroke-width="1.5"/>', t(262,156,'corrige','start'.replace('start','middle')), t(150,24,'inclinación'), t(70,162,'motor y rueda')))
