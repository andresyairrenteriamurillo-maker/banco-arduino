# -*- coding: utf-8 -*-
"""Actividades de cada taller según el nivel: 1 = 6°-7° (explorar), 2 = 8°-9° (comprender y modificar), 3 = 10°-11° (analizar y diseñar).
Cada tema trae: qué se aprende y una pregunta con respuesta por nivel."""
import re
VF = {'rojo': 2.0, 'amarillo': 2.1, 'verde': 2.2, 'azul': 3.2, 'blanco': 3.2}

T = {}
def tema(tipos, nombre, *qa):
    for t in tipos.split(): T[t] = (nombre, qa)

tema('led', 'el LED y su resistencia',
 ('¿Cuál es la pata larga del LED y a dónde se conecta?', 'La larga es el + (ánodo) y va hacia el pin, pasando por la resistencia. La corta es el − (cátodo) y va a GND.'),
 ('¿Qué pasaría si conectas el LED sin la resistencia de 220 Ω? ¿Qué colores tiene esa resistencia?', 'Pasa demasiada corriente y el LED se quema. Colores: rojo, rojo, café (y la banda de tolerancia).'), None)
tema('rgb', 'el LED RGB y la mezcla de colores',
 ('¿Qué tres colores de luz tiene por dentro el LED RGB?', 'Rojo, verde y azul.'),
 ('¿Qué valores de rojo, verde y azul (0 a 255) usarías para obtener amarillo? ¿Y para blanco?', 'Amarillo: 255, 255, 0 (rojo + verde). Blanco: 255, 255, 255.'),
 ('Cada color acepta 256 niveles. ¿Cuántos colores distintos se pueden formar en total?', '256 × 256 × 256 = 16 777 216 combinaciones.'))
tema('button', 'los botones como entradas',
 ('Cuando presionas el botón, ¿el Arduino lee HIGH o LOW?', 'LOW, porque se usa INPUT_PULLUP: suelto lee HIGH y presionado lee LOW.'),
 ('¿Para qué sirve INPUT_PULLUP en este circuito? ¿Qué pasaría si usaras solo INPUT, sin resistencia?', 'Activa una resistencia interna que mantiene el pin en HIGH. Con INPUT solo, el pin queda «flotando» y lee valores al azar.'),
 ('Un botón «rebota»: durante unos milisegundos cambia varias veces entre HIGH y LOW. ¿Qué error causaría en un contador y cómo se corrige en el programa?', 'Contaría varias pulsaciones en una. Se corrige esperando unos 20 a 50 ms y volviendo a leer, o ignorando cambios muy seguidos con millis().'))
tema('switch', 'el interruptor',
 ('¿En qué se diferencia un interruptor de un botón?', 'El interruptor se queda en la posición donde lo dejas; el botón vuelve solo cuando lo sueltas.'),
 ('¿Por qué aquí conviene un interruptor y no un botón?', 'Porque el estado (encendido o apagado) debe mantenerse sin tener que dejar el dedo presionado.'),
 ('¿Cómo lograrías con un botón el mismo efecto del interruptor? Escribe la idea en pseudocódigo.', 'Con una variable de estado: si se detecta una pulsación nueva, estado = !estado.'))
tema('pot slider', 'el potenciómetro y las entradas analógicas',
 ('Gira la perilla de un extremo al otro. ¿Cuál es el número más pequeño y cuál el más grande que puede leer el Arduino?', '0 y 1023.'),
 ('Si analogRead() entrega 512, ¿cuántos voltios hay en la pata central del potenciómetro?', '512 × 5 / 1023 ≈ 2,5 V.'),
 ('El convertidor del Arduino es de 10 bits y usa 5 V. ¿Cuál es el cambio de voltaje más pequeño que puede distinguir?', '5 V / 1024 ≈ 4,9 mV por paso.'))
tema('ldr', 'el sensor de luz (LDR)',
 ('Tapa el sensor con la mano: ¿el número sube o baja?', 'Baja: con menos luz, la lectura es menor en este circuito.'),
 ('¿Qué le pasa a la resistencia de la LDR cuando recibe más luz? ¿Por qué entonces sube la lectura?', 'Su resistencia baja, así que pasa más voltaje al pin analógico y la lectura aumenta.'),
 ('La LDR forma un divisor de voltaje con una resistencia de 10 kΩ a GND. Si la LDR vale 10 kΩ con cierta luz, ¿qué voltaje llega al pin y qué lectura da?', 'V = 5 × 10 / (10 + 10) = 2,5 V; lectura ≈ 512.'))
tema('lm35', 'el sensor de temperatura LM35',
 ('Acerca el dedo al sensor (sin apretarlo). ¿Qué le pasa a la temperatura?', 'Sube, porque el cuerpo está más caliente que el aire.'),
 ('El LM35 entrega 10 mV por cada grado. ¿Cuántos grados son 0,25 V?', '0,25 V = 250 mV; 250 / 10 = 25 °C.'),
 ('Demuestra por qué °C = lectura × 5 × 100 / 1023 y calcula la temperatura si la lectura es 61.', 'Voltios = lectura × 5 / 1023 y cada voltio son 100 °C. Con 61: ≈ 29,8 °C.'))
tema('ntc', 'el termistor NTC',
 ('¿Qué le pasa al número que lee el Arduino cuando el sensor se calienta?', 'Sube.'), ('NTC significa «coeficiente negativo de temperatura». ¿Qué le pasa a su resistencia cuando se calienta?', 'Baja.'),
 ('A 25 °C el termistor vale 10 kΩ y está en serie con otra resistencia de 10 kΩ. ¿Qué lectura esperas?', 'La mitad de 1023: unos 512.'))
tema('ds18b20', 'la sonda digital DS18B20', ('¿Por qué esta sonda sí se puede meter en el agua?', 'Porque viene sellada en una cápsula de metal.'),
 ('¿Por qué lleva una resistencia de 4,7 kΩ entre DATA y 5V?', 'Mantiene la línea de datos en HIGH para que la sonda y el Arduino puedan hablar por un solo cable.'),
 ('¿Qué ventaja tiene un sensor digital como este frente al LM35 cuando el cable es largo?', 'Envía números, no un voltaje: el ruido y la caída de voltaje del cable no cambian la medida.'))
tema('dht11', 'el sensor de temperatura y humedad DHT11',
 ('¿Qué dos cosas mide el DHT11?', 'La temperatura y la humedad del aire.'),
 ('¿Qué significa que la humedad relativa sea del 70 %? ¿Cómo se siente el cuerpo?', 'El aire tiene el 70 % del vapor de agua que podría contener a esa temperatura. Se siente bochorno porque el sudor se evapora menos.'),
 ('El DHT11 da una lectura por segundo, con un error de ±2 °C. ¿Para qué usos sería suficiente y para cuáles no?', 'Sirve para ambientes (salón, invernadero sencillo). No sirve para usos médicos ni procesos que exigen exactitud o cambios rápidos.'))
tema('sonar', 'el sensor ultrasónico y el eco',
 ('¿Qué animal se orienta como este sensor? Explica con tus palabras.', 'El murciélago (también el delfín): envía un sonido y escucha el eco.'),
 ('En el programa, el tiempo del eco se divide entre 58 para obtener centímetros. ¿Por qué hay que tener en cuenta la ida y la vuelta?', 'El sonido recorre la distancia dos veces. A unos 343 m/s tarda cerca de 29 µs por cm; ida y vuelta son 58 µs por cm.'),
 ('El sonido viaja a 343 m/s. Si el eco tarda 2 320 µs, ¿a qué distancia está el objeto? Comprueba el resultado dividiendo entre 58.', 'd = 343 × 0,00232 / 2 ≈ 0,398 m ≈ 40 cm; 2320 / 58 = 40 cm.'))
tema('buzzer', 'el sonido y la frecuencia',
 ('En tone(), un número más grande ¿produce un sonido más agudo o más grave?', 'Más agudo.'),
 ('La nota La tiene 440 Hz. ¿Qué significa ese número?', 'Que el zumbador vibra 440 veces por segundo.'),
 ('Calcula el periodo (en milisegundos) de un tono de 1000 Hz y de uno de 440 Hz.', 'T = 1/f: 1 ms y ≈ 2,27 ms.'))
tema('servo', 'el servomotor y los ángulos',
 ('Dibuja cómo queda el brazo del servo en 0°, 90° y 180°.', 'Tres posiciones: a un lado, al centro y al otro lado (media vuelta entre 0° y 180°).'),
 ('¿Por qué un servo sirve mejor que un motor común para mover una puerta o una barrera?', 'Porque va a un ángulo exacto y se queda allí; el motor común gira sin control de posición.'),
 ('El servo recibe un pulso de unos 1 ms para 0° y 2 ms para 180°, cada 20 ms. ¿Qué pulso corresponde a 90° y qué porcentaje del ciclo es?', '1,5 ms; 1,5 / 20 = 7,5 %. (Los límites exactos cambian según el servo.)'))
tema('motor ventilador', 'el motor y su velocidad',
 ('¿Qué debes cambiar en el programa para que el motor gire más despacio?', 'El número de analogWrite(): entre 0 y 255, uno menor da menos velocidad.'),
 ('¿Por qué en la vida real no se conecta el motor directo al pin del Arduino?', 'Un pin entrega máximo unos 20 a 40 mA y el motor pide cientos. Hace falta un transistor o un driver y pilas aparte.'),
 ('Con analogWrite(pin, 128) y una alimentación de 5 V, ¿qué voltaje promedio recibe el motor? ¿Para qué sirve el diodo en paralelo?', '128/255 × 5 ≈ 2,5 V. El diodo absorbe el pico de voltaje que genera el motor al apagarse.'))
tema('l298n', 'el puente H L298N',
 ('¿Qué hace el motor cuando se cambia IN1 por IN2?', 'Gira hacia el otro lado.'),
 ('Completa: IN1 HIGH e IN2 LOW → ____ ; IN1 LOW e IN2 HIGH → ____ ; los dos LOW → ____', 'Adelante; atrás; detenido.'),
 ('El L298N pierde cerca de 2 V por dentro. Si lo alimentas con 7,4 V, ¿qué voltaje llega al motor? ¿En qué se convierte la energía que se pierde?', 'Unos 5,4 V. Se convierte en calor; por eso trae disipador.'))
tema('relay', 'el relé: controlar una carga con otra energía',
 ('¿Qué significa el «clic» que suena en el relé?', 'Que el electroimán movió el contacto: se cerró (o abrió) el interruptor.'),
 ('¿Por qué se usa el contacto NO (normalmente abierto) y no el NC?', 'Con NO la carga queda apagada cuando el Arduino está apagado o falla: es más seguro.'),
 ('Explica por qué el lado de 5 V y el lado de 12 V del relé están aislados y qué ventaja da eso.', 'El contacto se mueve por un campo magnético, sin unión eléctrica. Una falla en la carga no daña el Arduino.'))
tema('pump12 valve12 lock12 fan12 strip12', 'las cargas de 12 V', None,
 ('¿Qué camino recorre la corriente de 12 V? Escríbelo en orden, desde el + de la fuente hasta el −.', 'Fuente + → COM del relé → NO del relé → + de la carga → − de la carga → fuente −.'),
 ('La carga trabaja con 12 V y 0,5 A. Calcula su potencia y la energía que gasta en 3 horas.', 'P = 12 × 0,5 = 6 W; E = 6 × 3 = 18 Wh.'))
tema('lcd oled', 'la pantalla y los mensajes',
 ('¿Cuántas letras caben en cada línea de la pantalla LCD?', '16 letras en cada una de las 2 líneas.'),
 ('¿Qué hace lcd.setCursor(0, 1)? ¿Cuál número es la columna y cuál la fila?', 'Pone el cursor en la columna 0 de la segunda línea. Primero va la columna y luego la fila; ambas empiezan en 0.'),
 ('La pantalla usa I2C con solo dos cables de datos. ¿Cómo sabe cada aparato que el mensaje es para él si hay varios conectados?', 'Cada uno tiene una dirección (por ejemplo 0x27 la LCD) y solo responde a la suya.'))
tema('keypad', 'el teclado matricial', ('¿Cuántas teclas tiene el teclado y cuántos cables usa?', '16 teclas y 8 cables.'),
 ('¿Cómo se leen 16 teclas con solo 8 cables?', 'Están en 4 filas y 4 columnas: cada tecla une una fila con una columna, y el Arduino revisa los cruces.'),
 ('Una clave de 4 dígitos usa solo números del 0 al 9. ¿Cuántas claves hay? Si alguien prueba una cada 3 segundos, ¿cuánto tardaría en probarlas todas? ¿Cómo lo evitarías?', '10⁴ = 10 000 claves; 30 000 s ≈ 8,3 horas. Se evita bloqueando el teclado tras 3 errores.'))
tema('rfid', 'las tarjetas RFID', ('¿Hay que meter la tarjeta en alguna ranura? ¿Cómo la lee?', 'No: basta con acercarla. El lector se comunica por ondas de radio.'),
 ('La tarjeta no tiene pila. ¿De dónde saca la energía para responder?', 'Del campo electromagnético que emite el lector.'),
 ('El UID de estas tarjetas se puede copiar. ¿Qué riesgo tiene usarlo como única llave y cómo lo mejorarías?', 'Alguien podría clonar la tarjeta. Se mejora con un segundo factor (clave o huella) y registrando los accesos.'))
tema('huella', 'el lector de huellas', ('¿Por qué una huella sirve como llave?', 'Porque cada persona tiene huellas distintas y siempre las lleva consigo.'),
 ('El lector guarda un «modelo» de la huella y no la foto. ¿Por qué es mejor así?', 'Ocupa menos memoria y protege la privacidad: con el modelo no se reconstruye fácilmente la huella.'),
 ('Una clave se puede cambiar, una huella no. ¿Qué cuidados debe tener una institución que guarda datos biométricos?', 'Son datos sensibles: pedir autorización, guardar solo lo necesario, protegerlos y borrarlos cuando ya no se usen.'))
tema('pir radar', 'el sensor de movimiento', ('¿Qué detecta el sensor: una silla quieta o una persona que camina?', 'La persona que se mueve.'),
 ('El sensor PIR detecta calor en movimiento. ¿Por qué puede fallar si apuntas a una ventana con sol o a un ventilador caliente?', 'Porque ve cambios de radiación infrarroja que no vienen de una persona y da falsas alarmas.'),
 ('Propón una prueba para medir el alcance y el ángulo del sensor. ¿Qué datos registrarías?', 'Caminar a distancias y ángulos conocidos, repetir varias veces y anotar detecciones y fallos por posición.'))
tema('obstaculo', 'el sensor infrarrojo de obstáculos', ('Prueba con un papel blanco y uno negro. ¿Con cuál detecta mejor?', 'Con el blanco: refleja más la luz.'),
 ('¿Por qué el sensor «ve» mejor los colores claros?', 'Emite luz infrarroja y mide la que rebota. Lo claro la refleja y lo negro la absorbe.'),
 ('La salida es LOW cuando detecta. ¿Qué cambios harías en el código si tu módulo trabajara al contrario?', 'Invertir la comparación: usar == HIGH donde dice == LOW, o negar la lectura con !.'))
tema('sonido', 'el sensor de sonido', ('¿Qué hace el módulo cuando aplaudes?', 'Su salida cambia un instante a HIGH.'), ('¿Para qué sirve el tornillo azul del módulo?', 'Ajusta la sensibilidad: qué tan fuerte debe ser el ruido.'),
 ('¿Cómo harías que solo reaccione a dos aplausos seguidos y no a cualquier ruido?', 'Guardar con millis() la hora del primer aplauso y exigir un segundo entre unos 200 y 800 ms después.'))
tema('vibracion inclinacion', 'el sensor de movimiento o inclinación', ('¿Qué tienes que hacer para que el sensor se active?', 'Moverlo, golpearlo o inclinarlo.'), ('¿Cómo evitarías que una vibración pequeña active la alarma?', 'Bajando la sensibilidad o exigiendo varias detecciones seguidas.'),
 ('¿Qué diferencia hay entre este sensor de sí/no y un acelerómetro?', 'Este solo indica si hubo movimiento; el acelerómetro mide cuánto y en qué dirección.'))
tema('hall reed ranura inductivo', 'el sensor sin contacto', ('¿El sensor tiene que tocar el objeto para detectarlo?', 'No, lo detecta sin contacto.'), ('¿Qué ventaja tiene detectar sin tocar, frente a un botón?', 'No se desgasta y puede contar objetos que se mueven muy rápido.'),
 ('Si el sensor da un pulso por vuelta y cuentas 15 pulsos en 10 segundos, ¿cuántas revoluciones por minuto son?', '15 / 10 × 60 = 90 rpm.'))
tema('tactil', 'el sensor táctil', ('¿Hay que hacer fuerza para que el sensor responda?', 'No: basta con tocarlo.'), ('¿Por qué responde al dedo y no a un lápiz de madera?', 'Porque detecta el cambio de capacitancia que produce el cuerpo, que conduce electricidad.'), ('¿Qué ventajas y desventajas tiene un botón táctil frente a uno mecánico?', 'No se desgasta y se limpia fácil; pero se puede activar sin querer y no se siente el «clic».'))
tema('llama', 'el sensor de llama', ('¿Por qué hay que probar este proyecto siempre con un adulto?', 'Porque el fuego quema: mejor probarlo en el simulador o con el docente.'), ('El sensor detecta luz infrarroja del fuego. ¿Qué otra cosa podría confundirlo?', 'El sol directo, un bombillo caliente o un control remoto.'), ('¿Cómo combinarías dos sensores para reducir las falsas alarmas de incendio?', 'Exigir llama y humo (o temperatura) a la vez, o que la señal dure unos segundos.'))
tema('laser laserrx', 'la barrera de luz', ('¿Qué pasa cuando algo corta el rayo?', 'El receptor deja de recibir luz y el programa lo detecta.'), ('¿Por qué nunca se debe apuntar el láser a los ojos?', 'Su luz está muy concentrada y puede dañar la retina.'), ('¿Cómo protegerías una puerta entera con un solo láser?', 'Haciéndolo rebotar en espejos para que cruce varias veces antes de llegar al receptor.'))
tema('gas mq3 mq135', 'el sensor de gas', ('¿Por qué hay que esperar un poco antes de confiar en el sensor?', 'Porque tiene un calentador por dentro y necesita calentarse.'), ('¿Qué deben hacer las personas si la alarma de gas suena de verdad?', 'No prender luces ni fósforos, cerrar la llave, abrir puertas y ventanas, salir y llamar a emergencias.'),
 ('El módulo entrega un número, no una concentración exacta. ¿Qué haría falta para expresarlo en ppm?', 'Calibrarlo con concentraciones conocidas y usar la curva del fabricante. Por eso no reemplaza un equipo certificado.'))
tema('lluvia nivel suelo suelocap', 'los sensores de agua y humedad', ('Moja un poco el sensor. ¿El número sube o baja? Anótalo.', 'Depende del sensor: el de nivel sube con más agua; el de lluvia y el de suelo bajan.'), ('¿Por qué el agua cambia la lectura del sensor?', 'Porque el agua con sales conduce la electricidad y cambia la resistencia (o la capacitancia) que se mide.'),
 ('Los sensores de contactos metálicos se oxidan con el uso. Propón dos formas de alargar su vida.', 'Encenderlos solo al medir (con un pin) y usar sensores capacitivos en vez de resistivos.'))
tema('turbidez ph', 'la calidad del agua', ('¿Un agua transparente siempre se puede tomar?', 'No: puede tener microbios o sustancias que no se ven.'), ('¿Qué indica el pH y cuál es el valor neutro?', 'Si el agua es ácida o básica; 7 es neutro.'), ('¿Por qué este proyecto no basta para decir que un agua es potable?', 'No mide microbios, metales ni cloro. La potabilidad exige análisis de laboratorio.'))
tema('flex fsr', 'los sensores de flexión y fuerza', ('¿Qué le pasa al número cuando doblas o aprietas el sensor?', 'Sube.'), ('¿Para qué sirve la función map() con este sensor?', 'Convierte el rango de la lectura en otro, por ejemplo en grados o porcentaje.'), ('¿Cómo calibrarías el sensor para que funcione igual con manos o pesos distintos?', 'Midiendo al inicio el valor mínimo y el máximo de cada usuario y usándolos en map().'))
tema('pulso', 'el pulso del corazón', ('Cuenta tus latidos durante 15 segundos y multiplica por 4. ¿Cuánto da?', 'En reposo suele dar entre 60 y 100 latidos por minuto.'), ('¿Cómo «ve» el sensor los latidos?', 'Ilumina la piel y mide cuánta luz vuelve: cambia cuando llega sangre en cada latido.'), ('Entre dos latidos pasan 800 ms. ¿Cuántos latidos por minuto son? ¿Por qué este proyecto no reemplaza un equipo médico?', '60 000 / 800 = 75 lpm. No está calibrado ni certificado y el movimiento altera la señal.'))
tema('acs712', 'la medida de corriente', ('¿Qué mide este sensor?', 'La corriente que pasa por un cable, en amperios.'), ('Con 0 A el sensor entrega 2,5 V. ¿Por qué no 0 V?', 'Para poder medir corriente en los dos sentidos: por encima y por debajo de 2,5 V.'),
 ('El sensor de 5 A cambia 185 mV por amperio. Si entrega 2,87 V, ¿qué corriente pasa? ¿Qué potencia es si el aparato funciona con 5 V?', '(2,87 − 2,5) / 0,185 = 2 A; P = 5 × 2 = 10 W.'))
tema('joystick', 'el joystick', ('¿Qué número entrega cada eje cuando sueltas la palanca?', 'Cerca de 512, la mitad.'), ('¿Por qué un joystick usa dos entradas analógicas?', 'Porque por dentro tiene dos potenciómetros: uno para X y otro para Y.'), ('El centro nunca da exactamente 512. ¿Cómo programarías una «zona muerta» para que nada tiemble?', 'Ignorar las lecturas entre, por ejemplo, 480 y 545.'))
tema('stepper', 'el motor paso a paso', ('¿Qué diferencia hay entre este motor y uno común?', 'Este avanza por pasos exactos.'), ('Una vuelta son 2048 pasos. ¿Cuántos pasos son 90°?', '2048 / 4 = 512 pasos.'), ('Con 2048 pasos por vuelta, ¿cuántos grados avanza en cada paso? ¿Cuántos pasos necesitas para 45°?', '360 / 2048 ≈ 0,176°; 256 pasos.'))
tema('hc05', 'la comunicación Bluetooth', ('¿Qué envía el celular cuando tocas un botón?', 'Una letra o un número.'), ('¿Por qué TXD de un aparato va a RXD del otro?', 'Porque lo que uno transmite, el otro lo recibe: van cruzados.'), ('El RXD del HC-05 trabaja a 3,3 V. Calcula el voltaje que le llega con un divisor de 1 kΩ y 2 kΩ desde 5 V.', '5 × 2 / (1 + 2) ≈ 3,33 V.'))
tema('irrx', 'el control infrarrojo', ('¿Qué pasa si pones la mano entre el control y el receptor?', 'Deja de funcionar: la luz no llega.'), ('¿Cómo sabe el Arduino qué botón se presionó?', 'Cada botón envía un código distinto y el programa lo compara.'), ('¿Por qué el control envía la luz parpadeando a 38 kHz?', 'Para que el receptor la distinga del sol y de otras luces.'))
tema('seg7 tm1637', 'los números en un display', ('¿Cuántos segmentos se prenden para formar el número 8?', 'Los 7 segmentos.'), ('¿Qué segmentos (a–g) se prenden para formar el 3?', 'a, b, c, d y g.'), ('Un display de 4 dígitos necesitaría muchos cables. ¿Cómo logra el TM1637 usar solo 2 de datos?', 'Recibe los datos en serie y su chip enciende los dígitos uno tras otro tan rápido que parecen fijos.'))
tema('max7219', 'la matriz de LED', ('¿Cuántos LED tiene la matriz de 8 × 8?', '64.'), ('Una fila se escribe como B10000001. ¿Qué LED se prenden?', 'El primero y el último de la fila.'), ('Escribe en binario y en decimal la fila que prende solo los cuatro LED del centro.', 'B00111100 = 60.'))
tema('neopixel', 'los LED direccionables', ('¿Cuántos pines usa el anillo para controlar sus 12 LED?', 'Uno solo.'), ('El primer LED es el número 0. ¿Qué número tiene el último de un anillo de 12?', 'El 11.'), ('Cada LED gasta hasta 60 mA. ¿Cuánto gastan 12 a todo brillo? ¿Alcanza el USB (500 mA)?', '720 mA: no alcanza. Hay que bajar el brillo o usar una fuente externa.'))
tema('encoder', 'la perilla rotatoria', ('¿La perilla tiene tope como el potenciómetro?', 'No, gira sin fin.'), ('¿Cómo sabe el programa hacia qué lado giras?', 'Compara cuál de las dos señales, CLK o DT, cambia primero.'), ('¿Cuándo escogerías un encoder y cuándo un potenciómetro?', 'Encoder para menús y giros sin límite; potenciómetro cuando importa la posición exacta, incluso al encender.'))
tema('hx711', 'la balanza', ('¿Qué hace el botón «tara»?', 'Pone la balanza en cero con lo que haya encima.'), ('¿Cómo calibrarías la balanza si solo tienes una bolsa de 500 g?', 'Pesándola y ajustando la escala hasta que marque 500.'), ('Si con 500 g el módulo entrega 210 000 unidades (sin peso, 0), ¿cuál es el factor de escala? ¿Cuánto pesa algo que da 84 000?', '210 000 / 500 = 420 unidades por gramo; 84 000 / 420 = 200 g.'))
tema('bmp280', 'la presión del aire', ('¿Qué pasa con la presión del aire cuando subes una montaña?', 'Baja.'), ('¿Por qué el sensor puede calcular la altura?', 'Porque la presión disminuye de forma conocida al subir.'), ('Cerca del nivel del mar la presión baja cerca de 1 hPa cada 8,4 m. ¿Cuánto cambia al subir un edificio de 25 m?', '25 / 8,4 ≈ 3 hPa menos.'))
tema('mpu6050', 'el acelerómetro y el control', ('¿Qué mide el sensor?', 'La inclinación y los giros.'), ('¿Por qué se usan juntos el acelerómetro y el giroscopio?', 'El primero es estable pero ruidoso; el segundo es rápido pero se desvía. Juntos se corrigen.'), ('Explica con tus palabras qué hace cada parte del control PID en este robot.', 'P corrige según el error actual, I según el error acumulado y D frena según la rapidez con que cambia.'))
tema('ds3231', 'el reloj de tiempo real', ('¿Por qué el módulo del reloj trae una pila?', 'Para no perder la hora cuando se apaga el Arduino.'), ('¿Por qué no basta con millis() para dar la hora?', 'Porque millis() empieza en cero cada vez que se enciende el Arduino.'), ('El DS3231 se atrasa o adelanta como máximo unos 2 segundos por cada millón. ¿Cuánto puede fallar en un año?', '31 536 000 s × 2 / 1 000 000 ≈ 63 s: cerca de un minuto.'))
tema('vibmotor', 'el motor de vibración', ('¿Dónde has sentido un motor como este?', 'En el celular o en el control de videojuegos.'), ('¿Por qué vibra si solo gira?', 'Su eje tiene un peso a un lado; al girar desequilibrado, vibra.'), ('¿Por qué una vibración es una buena alerta para personas con discapacidad visual o auditiva?', 'Porque se percibe con el tacto, sin necesidad de ver ni oír.'))
tema('ledpow', 'la lámpara LED', ('¿Qué gasta menos energía: un bombillo LED o uno antiguo?', 'El LED.'), ('¿Cuánta energía ahorra una luz que se apaga sola? ¿Cómo lo medirías?', 'Contando las horas que pasa apagada y multiplicando por su potencia.'), ('Un LED de 9 W reemplaza un bombillo de 60 W usado 5 horas al día. ¿Cuánta energía se ahorra en 30 días?', '(60 − 9) × 5 × 30 = 7 650 Wh = 7,65 kWh.'))
tema('electroiman', 'el electroimán', ('¿Qué objetos atrae el electroimán? Prueba con 5 y haz una lista.', 'Los de hierro o acero; no atrae plástico, madera, aluminio ni cobre.'), ('¿Qué ventaja tiene un electroimán frente a un imán común?', 'Se puede encender y apagar.'), ('Nombra dos formas de aumentar la fuerza de un electroimán.', 'Más vueltas de alambre, más corriente o un mejor núcleo de hierro.'))
tema('semaforo', 'el módulo semáforo', ('¿En qué orden cambian las luces de un semáforo?', 'Verde, amarillo, rojo y de nuevo verde.'), ('¿Por qué este módulo no necesita resistencias aparte?', 'Porque ya las trae en la placa.'), ('Diseña los tiempos para un cruce con más carros en una calle que en la otra. Justifica.', 'Más tiempo en verde para la calle con más carros, sin dejar esperar demasiado a la otra.'))

APLICA = {
 'Punto de partida': ('Dibuja un aparato de tu casa que funcione parecido.', 'Une dos ideas de este capítulo en un solo proyecto. Descríbelo.', 'Propón una automatización sencilla para el colegio con estas piezas: entradas, decisiones, salidas y límites.'),
 'Luces y LED': ('Dibuja un lugar de tu colegio o barrio donde pondrías estas luces.', 'Inventa una señal luminosa para el colegio. ¿Qué significaría cada luz?', 'Diseña un sistema de señalización para el colegio: usuarios, mensajes, piezas y consumo.'),
 'Botones e interruptores': ('Haz una lista de 5 aparatos de tu casa que se manejan con botones.', 'Cambia la función del botón para resolver un problema de tu salón. Explica cuál.', 'Diseña un panel de control accesible para una persona con movilidad reducida.'),
 'Sonido y música': ('Inventa un sonido que avise el cambio de clase. ¿Cómo sería?', 'Escribe una melodía corta con 5 notas y sus duraciones.', 'Propón una alerta sonora que también sirva a personas sordas. ¿Qué agregarías?'),
 'Perillas y señales analógicas': ('¿Qué aparatos de tu casa tienen una perilla? ¿Qué regula cada una?', 'Usa la perilla para controlar algo distinto. Describe qué cambiarías.', 'Diseña un control para el aula (luz, ventilación o volumen) con límites seguros.'),
 'Luz y oscuridad': ('¿En qué lugares sería útil una luz que se prende sola?', 'Mide la luz en 4 lugares del colegio y ordénalos de más oscuro a más claro.', 'Calcula cuánta energía ahorraría el colegio si sus luces se apagaran con luz natural.'),
 'Temperatura y clima': ('Mide la temperatura en 3 lugares del colegio y compáralas.', 'Registra la temperatura cada hora durante una mañana y haz la gráfica.', 'Diseña un sistema para mejorar la comodidad del aula con datos de una semana.'),
 'Distancia y movimiento': ('¿Para qué usarías este invento en tu casa?', 'Mide 5 distancias con el proyecto y con una regla. ¿Cuánto se equivoca?', 'Haz 10 medidas de la misma distancia. Calcula el promedio y el error porcentual.'),
 'Servos y motores': ('Dibuja otra máquina que podría mover este motor.', 'Construye con cartón un mecanismo nuevo para este motor y descríbelo.', 'Analiza el mecanismo: qué fuerza necesita, qué puede fallar y cómo lo mejorarías.'),
 'Pantallas': ('Escribe un mensaje de 16 letras para la entrada de tu salón.', 'Cambia lo que muestra la pantalla para que sirva en tu colegio.', 'Diseña la información que debería mostrar una pantalla en la entrada del colegio y de dónde saldrían los datos.'),
 'Seguridad y control de acceso': ('¿Por qué no se debe compartir una clave?', '¿Qué lugares del colegio necesitan control de acceso y cuáles no? Justifica.', 'Compara clave, tarjeta y huella: costo, seguridad, comodidad y privacidad. ¿Cuál recomiendas al colegio?'),
 'Hogar y ambiente': ('¿A quién de tu familia le serviría este proyecto? ¿Por qué?', '¿Qué problema de tu casa o barrio ayuda a resolver? ¿Qué le falta para usarse de verdad?', 'Evalúa el proyecto como solución real: costo, energía, mantenimiento e impacto ambiental.'),
 'Juegos': ('Inventa una regla nueva para el juego.', 'Haz el juego más difícil cambiando el programa. Explica el cambio.', 'Diseña un juego para enseñar un tema de otra materia con estas piezas.'),
 'Medición y ciencia': ('Mide algo tres veces. ¿Siempre da lo mismo?', 'Toma 5 medidas, calcula el promedio y haz una gráfica.', 'Plantea una pregunta de investigación que se responda con este instrumento. Define variables y procedimiento.'),
 'Robótica y vehículos': ('Dibuja tu propio robot y escribe para qué serviría.', 'Haz una pista de prueba y registra 5 recorridos. ¿Qué falló y por qué?', 'Propón una mejora del robot, impleméntala y compara los resultados antes y después.'),
 'Palitos y ligas': ('Decora tu maqueta y cuéntale al grupo cómo la hiciste.', 'Cambia una medida de la maqueta y compara cómo funciona.', 'Mejora la estructura para que resista más usando la misma cantidad de palitos.'),
}
MANUAL_Q = {
 1: [('¿Qué energía guarda la maqueta antes de moverse y en qué se transforma?', None), ('¿Qué pieza fue la más difícil de armar? ¿Cómo lo resolviste?', None)],
 2: [('Dibuja el camino de la corriente desde el + de las pilas hasta el −.', None), ('¿Qué parte del circuito «decide» cuándo se mueve el carro?', 'El módulo LDR: compara la luz con el valor ajustado y activa el relé.')],
 3: [('Compara esta versión sin programa con una hecha con Arduino: ventajas y límites.', 'Sin Arduino es más barata y simple, pero no se puede cambiar su comportamiento sin rehacer el circuito.')],
}
PINTXT = lambda v: v if v else None
FIJO = {'lcd': {'SDA': 'A4', 'SCL': 'A5'}, 'oled': {'SDA': 'A4', 'SCL': 'A5'}}
PATA = {'led': {'a': '+ (pata larga)'}, 'button': {'x': 'una pata'}, 'switch': {'x': 'una pata'}, 'pot': {'w': 'pata del centro'}, 'ldr': {'y': 'salida'}, 'lm35': {'o': 'salida'}, 'buzzer': {'p': '+'}, 'servo': {'s': 'señal (naranja)'}, 'motor': {'p': '+'}, 'sonar': {'t': 'TRIG', 'e': 'ECHO'}, 'relay': {'i': 'IN'}, 'rgb': {'r': 'R', 'g': 'G', 'b': 'B'}, 'joystick': {'x': 'VRx', 'y': 'VRy', 's': 'SW'}, 'tm1637': {'c': 'CLK', 'd': 'DIO'}, 'l298n': {'e': 'ENA', 'a': 'IN1', 'b': 'IN2'}, 'dht11': {'d': 'DATA'}, 'ventilador': {'a': 'INA', 'b': 'INB'}, 'semaforo': {'r': 'R', 'y': 'Y', 'v': 'G'}, 'neopixel': {'i': 'DIN'}, 'pir': {'o': 'OUT'}, 'radar': {'o': 'OUT'}}

def conexiones(p):
    out = []
    for c in p.get('componentes', []):
        pn = dict(c.get('pines') or {}); m = PATA.get(c['tipo'], {})
        for k, v in pn.items(): out.append((c['nombre'], m.get(k, 'señal' if len(pn) == 1 else k.upper()), v))
        for k, v in FIJO.get(c['tipo'], {}).items(): out.append((c['nombre'], k, v))
    return out

def lineas(p):
    """Cambios concretos que se pueden hacer en el programa: (línea, original, nuevo)."""
    R = []; L = (p.get('codigo') or '').rstrip('\n').split('\n')
    for n, l in enumerate(L, 1):
        s = l.split('//')[0]
        m = re.search(r'\bint ([A-Z_a-z]\w*) = (\d+);', s)
        if m and int(m.group(2)) >= 15 and not re.search(r'pin|led|boton|trig|echo|servo|buz', m.group(1), re.I): v = int(m.group(2)); R.append((0, n, f'{m.group(1)} = {v}', f'{m.group(1)} = {nuevo(v)}', v, 'const')); continue
        m = re.search(r'([\w().]+) (<|>|<=|>=) (\d+)(?=[) ])', s)
        if m and 'for' not in s and int(m.group(3)) >= 10: v = int(m.group(3)); R.append((1, n, m.group(0).lstrip('('), f'{m.group(1)} {m.group(2)} {nuevo(v)}'.lstrip('('), v, 'umbral'))
        for m in re.finditer(r'\bdelay\((\d+)\)', s):
            v = int(m.group(1))
            if v >= 100: R.append((2, n, m.group(0), f'delay({nuevo(v)})', v, 'delay')); break
        m = re.search(r'\btone\((\w+), (\d+)(, \d+)?\)', s)
        if m: v = int(m.group(2)); R.append((3, n, m.group(0), f'tone({m.group(1)}, {nuevo(v)}{m.group(3) or ""})', v, 'tono'))
        m = re.search(r'\banalogWrite\((\w+), (\d+)\)', s)
        if m and int(m.group(2)) > 40: v = int(m.group(2)); R.append((2, n, m.group(0), f'analogWrite({m.group(1)}, {max(40, v // 2)})', v, 'pwm'))
        m = re.search(r'\.write\((\d+)\)', s)
        if m and int(m.group(1)) >= 45: v = int(m.group(1)); R.append((2, n, m.group(0)[1:], f'write({45 if v != 45 else 120})', v, 'angulo'))
        m = re.search(r'\bprint(?:ln)?\("([^"]{4,})"\)', s)
        if m: R.append((5, n, f'el mensaje «{m.group(1).strip()}»', 'un mensaje tuyo', 0, 'texto'))
    R.sort(key=lambda r: (r[0], r[1])); out = []; vis = set(); tipos = {}
    for r in R:
        if r[2] in vis or tipos.get(r[5], 0) >= 2: continue
        vis.add(r[2]); tipos[r[5]] = tipos.get(r[5], 0) + 1; out.append(r[1:])
    return out

def pausa(cod):
    L = cod.split('\n'); ini = next((i for i, l in enumerate(L) if l.startswith('void loop')), 0); R = []
    for n, l in enumerate(L, 1):
        for m in re.finditer(r'\bdelay\((\d+)\)', l.split('//')[0]):
            if n > ini and int(m.group(1)) >= 50: R.append((int(m.group(1)), -n, m.group(0)))
    if not R: return None
    v, n, t = max(R); return (-n, t, '', v, 'delay')

def nuevo(v): return v * 2 if v < 60 else v // 2

EFECTO = {'delay': 'La pausa dura la mitad (o el doble): el cambio ocurre más rápido o más lento.', 'umbral': 'El programa reacciona con otro valor: antes o después que al principio.', 'const': 'Cambia el ajuste en todo el programa a la vez.', 'tono': 'El sonido se oye más grave (número menor) o más agudo (número mayor).', 'pwm': 'Baja el brillo o la velocidad.', 'angulo': 'El servo se detiene en otra posición.', 'texto': 'Aparece el mensaje nuevo.'}

def objetivos(p, nivel):
    ts = []
    for c in p.get('componentes', []):
        t = T.get(c['tipo']);
        if t and t[0] not in ts: ts.append(t[0])
    cod = p.get('codigo') or ''; prog = 'las librerías' if '#include' in cod and nivel == 3 else 'la decisión if / else' if 'if (' in cod else 'el ciclo loop() y las pausas'
    if not cod: return {1: ['Construir una maqueta siguiendo instrucciones en orden.', 'Reconocer de dónde sale la energía que la mueve.', 'Probar, medir y mejorar lo que construiste.'], 2: ['Armar un circuito con sensor y relé sin usar un programa.', 'Seguir el camino de la corriente en un circuito.', 'Ajustar y probar el circuito hasta que funcione.'], 3: ['Analizar un circuito de control sin microcontrolador.', 'Comparar soluciones con y sin programa.', 'Medir y documentar el funcionamiento.']}[nivel]
    a = ts[0] if ts else 'el circuito'; b = ts[1] if len(ts) > 1 else None
    if nivel == 1: return [f'Conocer {a}' + (f', y {b}.' if b else '.'), 'Armar el circuito siguiendo los colores de los cables.', f'Ver cómo trabaja {prog} en el programa.']
    if nivel == 2: return [f'Explicar {a}' + (f', y {b}.' if b else '.'), 'Armar el circuito y encontrar errores de conexión.', f'Modificar {prog} y predecir qué va a cambiar.']
    return [f'Analizar {a}' + (f', y {b},' if b else '') + ' con cálculos y medidas.', f'Interpretar {prog} y la estructura del programa.', 'Diseñar, probar y documentar una mejora propia.']

def preguntas(p, nivel, k=2):
    """Preguntas con respuesta sobre los componentes, sin repetir tema."""
    out = []; vis = set(); cs = p.get('componentes', [])
    orden = sorted({c['tipo'] for c in cs}, key=lambda t: (t in ('led', 'buzzer', 'button', 'lcd'), [c['tipo'] for c in cs].index(t)))
    for t in orden:
        d = T.get(t)
        if not d or d[0] in vis: continue
        q = d[1][nivel - 1]
        if t == 'led' and nivel == 3:
            col = next(c.get('color') for c in cs if c['tipo'] == 'led') or 'rojo'; v = VF.get(col, 2.0); i = (5 - v) / 220 * 1000
            q = (f'Calcula la corriente del LED {col} si su voltaje es {str(v).replace(".", ",")} V, la resistencia es de 220 Ω y el pin entrega 5 V. ¿Es segura para el pin?', f'I = (5 − {str(v).replace(".", ",")}) / 220 ≈ {i:.1f} mA. Sí: está por debajo de 20 mA.'.replace('.', ',', 0))
            q = (q[0], q[1].replace(f'{i:.1f}', f'{i:.1f}'.replace('.', ',')))
        if q: out.append(q); vis.add(d[0])
        if len(out) >= k: break
    if not cs: out = MANUAL_Q[nivel][:k]
    return out

def de_codigo(p, nivel):
    cod = p.get('codigo') or ''; C = lineas(p); d = pausa(cod); u = next((x for x in C if x[4] in ('umbral', 'const')), None)
    if not cod: return None
    if nivel == 1:
        if d: v = d[3]; s = f'{v / 1000:g}'.replace('.', ','); return (f'En la línea {d[0]} dice {d[1]}. ¿Cuántos segundos espera? (1000 = 1 segundo)', f'{s} segundos.')
        return ('¿Qué parte del programa se ejecuta una sola vez y cuál se repite siempre?', 'setup() se ejecuta una vez al encender; loop() se repite siempre.')
    if nivel == 2:
        m = re.search(r'for \(int \w+ = 0; \w+ < (\d+);', cod)
        if m: return (f'El programa tiene un ciclo for que termina cuando la variable llega a {m.group(1)}. ¿Cuántas veces se repite?', f'{m.group(1)} veces: de 0 a {int(m.group(1)) - 1}.')
        if 'else' in cod: return ('Busca un if / else en el programa. Escribe con tus palabras qué pasa cuando la condición se cumple y qué pasa cuando no.', 'Respuesta según el programa: el bloque del if se ejecuta si la condición es verdadera; el del else, si es falsa.')
        return ('Explica con tus palabras qué hace cada línea de loop().', 'Respuesta según el programa; revisa los comentarios del código.')
    if 'millis()' in cod: return ('El programa usa millis(). ¿Qué ventaja tiene frente a delay() en este proyecto?', 'Mide el tiempo sin detener el programa: puede seguir leyendo sensores o botones mientras espera.')
    if d: return (f'Durante {d[1]} (línea {d[0]}) el Arduino no hace nada más. ¿Qué problema puede causar en este proyecto? Reescribe esa parte con millis().', 'No lee entradas durante la pausa. Idea: guardar anterior = millis() y actuar cuando millis() − anterior >= tiempo.')
    if u: return (f'Justifica el valor de «{u[1]}» (línea {u[0]}). ¿Qué pasaría si la lectura oscila justo en ese límite y cómo lo evitarías?', 'La salida cambiaría sin parar. Se evita con histéresis: un límite para encender y otro distinto para apagar.')
    return ('Dibuja el diagrama de flujo de loop() e indica entradas, decisiones y salidas.', 'Respuesta según el programa.')
