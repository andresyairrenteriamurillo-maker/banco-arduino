# Carro de 4 motores que mira a los lados con un servo. Idea: video de DIY Electrix en Facebook.
from p_base import *
from p13_palitos import S, caja, t, N_SILI

def llanta(x, y): return f'<rect x="{x}" y="{y}" width="40" height="17" rx="5" fill="#2B3440"/><rect x="{x+13}" y="{y+(17 if y<100 else -9)}" width="14" height="9" fill="#F4C430" stroke="#7A6240"/>'
def onda(d): return f'<path d="{d}" fill="none" stroke="#2B8A3E" stroke-width="2.5" stroke-dasharray="5 4" marker-end="url(#fl)"/>'

P('Carro 4x4 que mira a los lados y esquiva obstáculos', 'Robótica y vehículos', 3,
  ['carro 4x4', 'carro de 4 motores', 'carro esquiva obstaculos con servo', 'robot evasor con servo', 'obstacle avoiding car', 'carro autonomo', 'carro l298n ultrasonico'],
  'Un carro de 4 motores con el sensor montado en un servo: si encuentra un obstáculo frena, retrocede, mira a los dos lados y se va por donde hay más espacio.',
  [C('sonar', 'Ojos (ultrasónico)', t='D11', e='D12'), C('servo', 'Cuello del sensor', s='D9'),
   C('l298n', 'Motores izquierdos', e='D5', a='D7', b='D8'), C('l298n', 'Motores derechos', e='D6', a='D4', b='D2')],
  SERVO_INC + '''Servo cuello;

const int TRIG = 11, ECHO = 12;          // sensor ultrasónico
const int ENA = 5, IN1 = 7, IN2 = 8;     // los 2 motores izquierdos
const int ENB = 6, IN3 = 4, IN4 = 2;     // los 2 motores derechos

// Ajustes: cámbialos según tu carro
int LIMITE = 25;         // distancia para frenar, en cm
int VELOCIDAD = 150;     // de 0 a 255
int TIEMPO_GIRO = 450;   // milisegundos que dura un giro
int ESPERA = 500;        // tiempo para que el servo llegue y mida

int medir() {
  digitalWrite(TRIG, LOW); delayMicroseconds(2);
  digitalWrite(TRIG, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  long tiempo = pulseIn(ECHO, HIGH, 25000);
  if (tiempo == 0) return 300;           // no hubo eco: camino libre
  return tiempo / 58;                    // pasa el tiempo a centímetros
}

void mover(int izq, int der) {           // 1 adelante, -1 atrás, 0 quieto
  digitalWrite(IN1, izq > 0 ? HIGH : LOW);
  digitalWrite(IN2, izq < 0 ? HIGH : LOW);
  digitalWrite(IN3, der > 0 ? HIGH : LOW);
  digitalWrite(IN4, der < 0 ? HIGH : LOW);
  analogWrite(ENA, izq == 0 ? 0 : VELOCIDAD);
  analogWrite(ENB, der == 0 ? 0 : VELOCIDAD);
}

int mirar(int angulo) {                  // gira el sensor y mide
  cuello.write(angulo);
  delay(ESPERA);
  return medir();
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT); pinMode(ECHO, INPUT);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  cuello.attach(9);
  cuello.write(90);                      // mira al frente
  delay(2000);                           // tiempo para ponerlo en el piso
}

void loop() {
  int frente = medir();

  if (frente > LIMITE) {
    mover(1, 1);                         // camino libre: adelante
    delay(40);
    return;
  }

  mover(0, 0);                           // obstáculo: frena
  Serial.print("Obstaculo a "); Serial.print(frente); Serial.println(" cm");
  delay(200);
  mover(-1, -1);                         // retrocede un poco
  delay(350);
  mover(0, 0);

  int derecha = mirar(20);
  int izquierda = mirar(160);
  cuello.write(90);
  delay(ESPERA);
  Serial.print("Izquierda: "); Serial.print(izquierda);
  Serial.print("  Derecha: "); Serial.println(derecha);

  if (izquierda <= LIMITE && derecha <= LIMITE) {
    Serial.println("Encerrado: media vuelta");
    mover(1, -1);
    delay(TIEMPO_GIRO * 2);
  } else if (derecha >= izquierda) {
    Serial.println("Giro a la derecha");
    mover(1, -1);
    delay(TIEMPO_GIRO);
  } else {
    Serial.println("Giro a la izquierda");
    mover(-1, 1);
    delay(TIEMPO_GIRO);
  }
  mover(0, 0);
  delay(100);
}
''',
  'El sensor mide todo el tiempo lo que hay al frente. Si algo está a 25 cm o menos, el carro frena, retrocede y el servo gira el sensor a la derecha (20°) y a la izquierda (160°). El programa compara las dos distancias y escoge la mayor. Para girar, las ruedas de un lado van hacia adelante y las del otro hacia atrás, como un tanque.',
  'Agrega una segunda velocidad: que el carro vaya más despacio cuando el obstáculo esté entre 25 y 50 cm.',
  notas=['En el simulador: presiona Ejecutar y baja la distancia del sensor a menos de 25 cm. Para que escoja un lado, sube ESPERA a 3000 y cambia la distancia mientras el servo mira a cada lado.',
         'En la vida real es UN solo L298N para los 4 motores: los 2 izquierdos juntos en OUT1 y OUT2, y los 2 derechos juntos en OUT3 y OUT4. Quita los puentes (jumpers) de ENA y ENB.',
         'El cable de +5V del L298N solo va en el simulador. En el carro real no lo conectes al 5V del Arduino, porque el módulo ya fabrica sus propios 5 V.',
         'Si una rueda gira al revés, cambia de lugar los dos cables de ese motor.',
         'No sujetes las ruedas con el carro andando: con 2 motores por lado el L298N se calienta mucho.',
         'Si el carro gira de más o de menos, cambia TIEMPO_GIRO. Depende del piso y de la carga de las pilas.',
         'El sensor no ve bien telas, patas delgadas de sillas ni paredes en diagonal. Pruébalo en el piso, lejos de escaleras.',
         'Las pilas 18650 son delicadas: usa pilas con protección, nunca unas el + con el −, y cárgalas solo con su cargador. Pide ayuda al docente.', N_SILI],
  extra=['4 motores TT con reductora y sus 4 ruedas', '1 módulo L298N (maneja los 4 motores)', '2 pilas 18650 con protección y su portapilas en serie (7,4 V)', 'Interruptor',
         'Chasis: MDF, acrílico o cartón grueso de unos 20 × 12 cm', 'Soporte para el sensor o un palito de paleta', 'Tornillos o silicona'])
PROJ[-1].update(
  pasos=['Suelda un cable rojo y uno negro a cada motor. Pide ayuda al docente con el cautín.',
         'Pega los 4 motores debajo del chasis, uno en cada esquina y bien derechos, y ponles las ruedas.',
         'Une rojo con rojo y negro con negro los 2 motores de la izquierda. Haz lo mismo con los 2 de la derecha.',
         'Fija encima el portapilas atrás, y el Arduino y el L298N en el centro. Abre 2 huecos para subir los cables de los motores.',
         'Pega el servo adelante, en el centro. Carga un programa con write(90) y monta el sensor en el servo mirando al frente.',
         'Conecta los motores izquierdos a OUT1 y OUT2, y los derechos a OUT3 y OUT4.',
         'Con el interruptor apagado, lleva el + de las pilas (pasando por el interruptor) al borne de 12 V del L298N y al pin VIN del Arduino. El − va al GND del L298N y al GND del Arduino.',
         'Conecta ENA, IN1, IN2, ENB, IN3 e IN4, el servo y el sensor como muestra el circuito.',
         'Carga el código con las pilas apagadas y las ruedas en el aire. Desconecta el USB, enciende el carro y comprueba que todas las ruedas giren hacia adelante. Después ponlo en el piso.'],
  dibujo=S(llanta(62,31), llanta(162,31), llanta(62,150), llanta(162,150), caja(56,57,158,84,'#C79A63',5),
           caja(64,68,34,62,'#2B3440'), caja(68,72,11,54,'#D6336C'), caja(83,72,11,54,'#D6336C'),
           caja(112,64,56,34,'#0B7CB5'), caja(112,104,40,32,'#C62828'), caja(120,110,16,20,'#1D1F23',1),
           caja(184,90,26,18,'#2F7DE1'), caja(212,76,12,46,'#C9CED3'), '<circle cx="226" cy="88" r="7" fill="#8A97A5"/><circle cx="226" cy="110" r="7" fill="#8A97A5"/>',
           onda('M240 99 L290 99'), onda('M236 80 L270 38'), onda('M236 118 L270 160'),
           t(81,20,'4 motores con ruedas','start').replace('x="81"','x="62"'), '<g fill="#fff" font-size="10">', t(140,85,'Arduino'), '</g>',
           t(197,84,'servo').replace('<text','<text font-size="10"'), t(173,124,'L298N').replace('<text','<text font-size="10"'), t(28,103,'pilas'), t(262,184,'mira a los 3 lados'), t(262,24,'sensor')))
