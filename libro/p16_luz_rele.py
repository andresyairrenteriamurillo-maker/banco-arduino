# Carro que avanza hacia la luz con un relé, sin Arduino. Idea: reel de Eazytronic Robotic Classes en Facebook.
from p13_palitos import MANUAL, S, caja, cuerda, t, N_SILI
from p15_carro4x4 import llanta

R, N, A = '#D6336C', '#16202E', '#1D5FBF'
def w(d, c): return cuerda(d, c, 2)
def tt(x, y, s, f='#16202E', a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="10" fill="{f}">{s}</text>'

MANUAL.append(dict(
  titulo='Carro que sigue la linterna con un relé', cat='Robótica y vehículos', nivel=2,
  keys=['carro seguidor de luz', 'robot seguidor de luz sin arduino', 'light following robot', 'carro con rele', 'sensor de luz ldr', 'linterna', 'carro sin programar'],
  idea='Un carro que arranca cuando le alumbras el frente con una linterna y se detiene cuando la apagas. No lleva Arduino ni programa: solo un sensor de luz y un relé.',
  explica='El módulo LDR compara la luz que recibe con la que ajustaste en su tornillo azul. Cuando hay suficiente luz, su salida DO baja a 0 V y activa el relé. El relé es un interruptor movido por un electroimán: al activarse une COM con NO y les pasa la corriente de las pilas a los dos motores. Sin luz se suelta y el carro para.',
  reto='Haz que también gire: usa 2 módulos LDR, uno a cada lado, y 2 relés. Conéctalos cruzados: el sensor izquierdo mueve el motor derecho y el sensor derecho mueve el izquierdo. Después compáralo con el «Robot seguidor de luz», que hace lo mismo con Arduino.',
  materiales=['1 módulo sensor de luz LDR de 3 o 4 pines (con salida DO)', '1 módulo relé de 5 V de 1 canal', '2 motores TT con reductora y sus ruedas', '1 rueda loca', 'Chasis de acrílico, MDF o cartón grueso',
              '4 pilas AA recargables (4,8 V) con portapilas', '1 interruptor', '1 condensador de 470 µF (recomendado)', 'Mini protoboard y cables', 'Destornillador pequeño', 'Una linterna o la luz del celular'],
  pasos=['Fija los 2 motores debajo del chasis, uno a cada lado, y ponles las ruedas. Pon la rueda loca en la otra punta para que no se arrastre.',
         'Pega el módulo LDR en el frente, mirando hacia adelante. Pega encima el relé, la mini protoboard y el portapilas.',
         'Con el interruptor apagado, lleva el + de las pilas (pasando por el interruptor) a una fila de la protoboard: será la fila +. Lleva el − a otra fila: será la fila −.',
         'Pon el condensador entre esas dos filas, con la pata marcada con − en la fila −.',
         'Módulo LDR: VCC a la fila +, GND a la fila − y DO al pin IN del relé. Si tiene un pin AO, déjalo libre.',
         'Módulo relé: VCC a la fila + y GND a la fila −.',
         'Tornillos del relé: lleva la fila + a COM. De NO saca un cable a un terminal de cada motor.',
         'Lleva el otro terminal de cada motor a la fila −.',
         'Levanta el carro y enciende el interruptor. Gira el tornillo azul del LDR hasta que el relé haga «clic» solo cuando lo alumbras.',
         'Si una rueda gira al revés, cambia de lugar los dos cables de ese motor. Después ponlo en el piso y guíalo con la linterna.'],
  notas=['Avanza en línea recta: con un solo sensor no puede girar. Para eso está el reto.',
         'Hay relés que se activan al contrario. Si el carro anda en lo oscuro y para con la luz, pasa el cable de los motores de NO a NC.',
         'En el video usan 2 pilas 18650. Aquí van 4 AA recargables porque su voltaje sirve para el sensor y el relé de 5 V, y son más seguras para el salón. No conectes 2 pilas 18650 en serie (7,4 V) directo a estos módulos.',
         'Nunca conectes este relé a la corriente de la casa (110 V).',
         'Pruébalo en un lugar con poca luz. Con sol directo el sensor siempre está activado.', N_SILI],
  dibujo=S(llanta(112,31), llanta(112,150), caja(26,57,212,84,'#DCE6EC',6),
           caja(34,66,48,66,'#2B3440'), ''.join(caja(38+k*11,70,9,58,'#E8590C',2) for k in range(4)),
           caja(92,74,34,50,'#fff'), caja(146,66,44,38,'#0B5C8A'), caja(150,70,20,30,'#2F7DE1',1), caja(212,88,34,22,'#1F4FB5'), '<circle cx="250" cy="99" r="6" fill="#E9C48A" stroke="#7A6240"/>',
           w('M82 80 L98 80', R), w('M82 118 L98 118', N), w('M120 80 L146 80', R), w('M190 90 L202 90 L202 95 L212 95', A),
           w('M120 114 L205 114 L205 104 L212 104', N), '<path d="M288 82 L288 116 L256 128 L256 70 Z" fill="#FFE27A" opacity=".75"/>', caja(292,84,26,30,'#5D6975'), caja(286,80,8,38,'#8A97A5'),
           tt(58,152,'pilas'), tt(174,52,'relé'), tt(109,102,'filas'), tt(229,124,'LDR'), t(300,54,'linterna').replace('x="300"','x="286"'), t(132,20,'2 motores con ruedas'), t(200,186,'avanza hacia la luz →'))))
