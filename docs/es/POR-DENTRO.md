# Por dentro

## Empezar

Este repositorio no trae el juego: trae la manera de volver a montarlo desde tu
propia copia y de comprobar que lo que sale es exactamente el cartucho.

### Lo que hace falta

Tu propio volcado del cartucho, en la raíz y con este nombre:

| | |
|---|---|
| fichero | `hyperolympic2.rom` |
| tamaño | 16.384 bytes |
| sha256 | `f254764f4bd1634f50abcdabe5813d133d719197216071772845983ffabad22d` |

Y `pasmo`, `z80dasm` y Python 3. Para las medidas del emulador, openMSX.

### La orden que lo hace todo

```sh
make comprueba   # ¿es este el volcado bueno?
make             # traza, genera el listado, lo reensambla y pasa los tests
```

`make` acaba en verde o no acaba. La línea que importa es ésta:

```
  ensamblado : 16384 bytes  f254764f...abad22d
  original   : 16384 bytes  f254764f...abad22d
OK: reproducible byte a byte
```

### Las otras órdenes

```sh
make verify     # la prueba que decide: reensamblar tiene que dar la ROM
make sanity     # lo que el reensamblado NO puede cazar
make densidad   # cuánto está comentado, rutina por rutina
make imagenes   # dibuja bloques de la ROM para mirarlos
make test       # los tests del listado
make web        # regenera esta web
```

### Por qué `verify` no basta

Reensamblar y obtener los mismos bytes demuestra que el listado es **fiel**, no
que sea **correcto**. Si unos gráficos se leyeran como instrucciones, los bytes
saldrían idénticos igual: lo único que mentiría es el listado.

Por eso `make sanity` hace tres comprobaciones más, y las tres son las que de
verdad se ganan el sueldo:

- **ningún byte declarado como datos puede salir como código**, y al revés;
- **ningún punto de entrada puede caer dentro de una zona de datos**;
- **ni un byte del cartucho sin asignar** — el presupuesto tiene que sumar
  16.384, repartidos entre código al que el trazador llega de verdad y rangos
  de datos con nombre y explicación.

### Y una cuarta, que aquí importa más que en ningún sitio

**Ninguna anotación puede citar una dirección del cartucho hermano, ni nombrar
sus pruebas.**

Este cartucho y Hyper Olympic 1 son casi el mismo programa: el 83,4 % de las
instrucciones de aquél aparecen aquí. Aprovecharlo es lo sensato, y las
anotaciones del código compartido se traen con `tools/porta_notas.py`, que
alinea las dos ROM instrucción a instrucción con los operandos de dieciséis bits
puestos a cero. Pero eso coloca cada comentario en la dirección buena **sin
cambiar lo que dice**: un comentario que es verdad allí puede ser mentira aquí.

`tools/repasa_el_porte.py` es el guardián. La regla es exacta y no tiene
heurística: toda dirección citada dentro de un comentario —o dentro de una
página de esta web— tiene que ser arranque de instrucción o caer en un rango de
datos **de este cartucho**, y ninguna anotación puede nombrar las pruebas del
otro. Perdona tres cosas, y cada una con su razón escrita en el código: las
casillas cero de las tablas indexadas desde uno, las frases que se están
comparando con el hermano a propósito, y las dos páginas comparativas, cuyo
asunto es precisamente el otro binario.

No es un guardián decorativo. Cazó nueve direcciones citadas que aquí no
existían —seis desplazadas un byte y tres apuntando a otra rutina— y una
cabecera de bloque que seguía titulando el vuelo con el nombre de la prueba del
hermano, el martillo, que este cartucho no tiene.

Y hay un segundo guardián, `tools/cifras_portadas.py`, que vigila lo que el
primero no puede ver: si un comentario es idéntico a uno del hermano, la
instrucción que anota tiene que ser también la misma, una vez puestos a cero los
operandos de dieciséis bits. Cazó los dos comentarios de 0x4389, que decían «32
sprites» cuando aquí el `ld bc,01afeh` carga 26.

### Qué hay dentro

| | |
|---|---|
| `src/hyperolympic2.asm` | el listado, generado; no se edita a mano |
| `src/hyperolympic2.notes` | las anotaciones, ancladas a dirección |
| `src/hyperolympic2.entries` | los puntos de entrada, cada uno justificado |
| `src/hyperolympic2.nocode` | las zonas que el trazador tiene prohibidas |
| `medidas/` | lo medido en openMSX, con las tablas en crudo |
| `tools/` | el trazador, el generador del listado y los recorredores |
| `docs/` | esta web |

Los comentarios viven **aparte** del listado, anclados a la dirección que
describen. Así sobreviven a un retrazado: si mañana el trazador reparte el
binario de otra forma, los comentarios siguen cayendo donde tienen que caer.

### Lo que no está aquí

La imagen del cartucho. Ni ésta ni ninguna otra: es de Konami y no se
distribuye. Ver [AVISO-LEGAL.md](https://github.com/antxiko/HyperOlympic2-disassembly/blob/main/AVISO-LEGAL.md).

## El cartucho

Dieciséis kilobytes en la página 1, sin un solo cambio de banco. Todo lo que
hace el juego cabe entre 0x4000 y 0x7FFF.

### La cabecera

Los dieciséis primeros bytes son la cabecera que lee la BIOS: la firma `AB` y
cuatro punteros. **Solo INIT tiene valor** (0x4081); STATEMENT, DEVICE y TEXT
van a cero. O sea que el cartucho no añade órdenes al BASIC ni se declara como
dispositivo: arranca y se queda con la máquina.

### Lo que hace INIT, y por qué no vuelve

INIT se prepara la casa y se va:

1. engancha la interrupción en **H.KEYI** (0xFD9A) con un `jp` a 0x4010;
2. limpia 0xE000-0xE3FE y pone la pila justo encima, en 0xE3FE;
3. calla el PSG poniendo a cero sus registros **8, 9 y 10**, que son los tres
   de volumen: no los de tono, que a cero no callarían nada;
4. fija en el VDP la dirección de escritura 0x81A2 —y no escribe nada detrás;
   ver [Preguntas abiertas](CURIOSIDADES.html)—, y pone el registro 15 del
   PSG, el puerto de salida, a 0xCF;
5. apaga el piloto de CAPS;
6. copia los cuatro récords del mundo de 0x517B a 0xE040;
7. coloca la flecha del menú en la primera línea.

A partir de ahí **el programa principal y la interrupción se reparten el
trabajo**. La interrupción lleva el reloj, los mandos y lo que tiene que ir a
ritmo de pantalla; el principal, la máquina de estados del juego.

### El mapa de la memoria

La RAM de trabajo es 0xE000-0xE3FE, con la pila arriba del todo. Está repartida
por zonas, y cada una tiene su explicación en el listado:

| tramo | qué es |
|---|---|
| 0xE000-0xE001 | contador de cuadros y espera en unidades de 32 |
| 0xE002-0xE017 | el estado de la partida: quién juega, con qué, ronda y prueba |
| 0xE019-0xE01C | el menú: dónde está la flecha y qué línea elegida |
| 0xE01D-0xE01E | los dos semáforos de la interrupción |
| 0xE020-0xE02E | el estado del intento y de la prueba, bit a bit |
| 0xE040-0xE04B | los cuatro récords del mundo, tres bytes BCD cada uno |
| 0xE051-0xE052 | la marca a batir de esta ronda |
| 0xE060-0xE09F | los marcadores que se pintan |
| 0xE0A0-0xE0FF | los dos atletas: velocidad, ángulo, marca y postura |
| 0xE120-0xE15F | cuatro fichas de actor de 16 bytes |
| 0xE160-0xE190 | los tres canales del reproductor de sonido |
| 0xE200-0xE22F | el estado de la jabalina y del salto de altura |
| 0xE230-0xE2CF | el papel donde se montan las figuras antes de subirlas |

### Los dos semáforos de la interrupción

Merecen párrafo aparte porque son la clave de que esto no se rompa.

- **0xE01E, el candado.** Si está puesto, la interrupción se va sin tocar nada.
  Lo usa quien no puede permitirse que le interrumpan a mitad.
- **0xE01D, el aviso.** La interrupción lo pone al entrar. Lo mira quien
  estuviera fijando una dirección de VRAM: si la interrupción ha pasado por
  medio, la dirección ya no vale y hay que repetirla.

Ese segundo es el truco fino. Fijar una dirección en el VDP son dos escrituras
al puerto de control, y si la interrupción se cuela entre ellas —y ella también
escribe en el VDP— lo que venga detrás se escribe en el sitio equivocado. En vez
de prohibir la interrupción, se deja pasar y se comprueba después.

### La pantalla

SCREEN 2, con los tres tercios:

| tabla | dirección |
|---|---|
| nombres | 0x3800 |
| patrones | 0x2000 |
| color | 0x0000 |
| atributos de sprite | 0x3B00 |
| patrones de sprite | 0x1800, de 16x16 |

Los ocho registros del VDP salen de `registros_del_vdp` (0x4E5C), y son **byte a
byte los mismos** que en el cartucho hermano.

En el listado, las direcciones de VRAM aparecen **con el bit 14 puesto**
(sumado 0x4000) cuando se va a escribir, que es como lo pide el VDP: por eso
0x7800 es la tabla de nombres y 0x5800 los patrones de sprite. Al leer un
volcado conviene tenerlo presente o los números no cuadran.

### Veintiséis sprites, no treinta y dos

`SUBE_LOS_COLORES_DE_LOS_SPRITES` (0x4388) sube `colores_de_los_sprites`
(0x5161) a la tabla de atributos con la fila a 0xD1, o sea escondidos fuera de
la pantalla, y son **veintiséis**: `ld bc,01afeh`. En Hyper Olympic 1 la misma
rutina sube treinta y dos.

Y la tabla de posturas (`posturas_del_atleta`, 0x713C) tiene **dieciocho**
entradas contra las veinticinco de allí. Estas cuatro pruebas necesitan menos
figuras que aquéllas.

### Cinco tablas indexadas desde uno

Un patrón que se repite y que despista al leer el listado: hay tablas cuya
dirección registrada cae **dos bytes por delante** de la primera casilla útil,
porque el índice empieza en uno y el código avanza `2*indice` antes de leer.

| tabla | lo que dice el código | dónde empieza de verdad |
|---|---|---|
| rótulos de la prueba | 0x4F1C | 0x4F1E |
| pantallas de la prueba | 0x4F24 | 0x4F26 |
| marcadores de la prueba | 0x4F2C | 0x4F2E |
| punteros de melodía | 0x6E62 | 0x6E64 |
| fichas de la prueba | 0x7B6B | 0x7B6D |

No es un error: la casilla cero no se usa nunca.

### La valla se dibuja en dos papeles

Un actor normal monta su figura en 0xE230 y la sube de una vez. La valla no cabe
en una fila: 0x7AB3 monta la mitad de arriba en 0xE230 y la de abajo en 0xE270,
y las sube por separado, cada una a su fila de la tabla de nombres. **Es el
único actor del cartucho que hace esto.**

### Los actores se empujan unos a otros

Las cuatro fichas de actor viven **seguidas** en 0xE120, 0xE130, 0xE140 y
0xE150, de dieciséis bytes cada una. Y eso no es casualidad: el bit 2 de una
ficha hace que ese actor suba el contador de la que tiene **0x11 bytes por
detrás**, y el bit 3 el de la que tiene **0x0F por delante**.

Así el decorado se arrastra en cadena sin que nadie lleve una lista de quién
empuja a quién: la relación está en la distancia entre las fichas.

### Doce bytes que no lee nadie

En 0x4E64, pegados a los registros del VDP, hay tres grupos de cuatro bytes con
pinta de filas de la tabla de atributos de sprite: `00 70 38 70 / 00 A0 38 70 /
00 F0 38 F0`. **Ningún puntero de la ROM cae ahí** y nadie los lee.

Están también en Hyper Olympic 1, byte a byte iguales y tan muertos como aquí.
Los dos cartuchos heredaron el mismo cadáver.

### Lo que no lleva

**La marca oculta de Konami no está.** Muchos cartuchos de la casa esconden al
final de la ROM su número de catálogo RC-7xx y el título en katakana, detrás del
relleno; lo descubrió **Manuel Pazos**
([@ManuelPazosMSX](https://twitter.com/ManuelPazosMSX)). Aquí los dos últimos
bytes son `0xFF` y delante hay código del reproductor de sonido. Se comprobó con
`tools/marca_konami.py`, que en el mismo tiro **sí** la encuentra en otro
cartucho de la casa, así que el método funciona.

## El código

Dieciséis kilobytes repartidos en 9.872 bytes de código y 6.512 de datos. No hay
ningún cambio de banco ni ningún truco de carga: el programa entero está a la
vista entre 0x4000 y 0x7FFF.

Y hay una cosa que conviene saber antes de leer nada: **este cartucho es, en su
mayor parte, el mismo programa que Hyper Olympic 1**. Alineando las dos ROM
instrucción a instrucción, 4.195 de las 5.032 instrucciones de aquél aparecen
aquí: el 83,4 %. Lo que sigue vale para los dos salvo donde se diga.

### Dos hilos que se reparten el trabajo

**La interrupción** (`INTERRUPCION`, 0x4010) entra por el gancho H.KEYI que INIT
rellena con un `jp`, y hace todo lo que tiene que ir a ritmo de pantalla: lee
los mandos, mueve el reproductor de sonido, cuenta el reloj y llama al motor de
la prueba que se esté jugando. Es donde ocurre el juego.

**El principal** lleva la máquina de estados: montar el decorado, esperar a que
acabe el intento, repartir puntos, pasar de ronda. Casi siempre está esperando a
que la interrupción le ponga un bit.

### Los cuatro motores, y de dónde salen

Aquí está lo interesante de este cartucho. Las cuatro pruebas son nuevas, pero
solo dos motores lo son:

| prueba | motor | de dónde viene |
|---|---|---|
| 110 vallas y 1500 m | `MOTOR_DE_LA_CARRERA` (0x5187) | el mismo que las carreras del hermano |
| jabalina | `MOTOR_DE_LA_JABALINA` (0x680A) | escrito aquí, sobre el molde del salto |
| salto de altura | `MOTOR_DEL_SALTO_DE_ALTURA` (0x6A2C) | **el motor del martillo, reaprovechado** |

Ese tercero es el que más dice. El motor que en el cartucho hermano hacía girar
el martillo —tomar impulso, marcar el ángulo con el botón y soltar— es
exactamente el que aquí levanta al saltador de altura. Cambia lo que se dibuja,
no la mecánica.

Y hay un cuarto trozo que no es un motor pero se comporta como si lo fuera:
`AVANZA_EL_TIRO` (0x7D2B), que calcula el vuelo. Lo usan la jabalina y el salto,
y es lo único del cartucho que hace cuentas de verdad.

### Lo que este cartucho añade: 2.227 bytes

Alineando las dos ROM con `porta_notas.py`, los bytes de código de este cartucho
que **no** tienen pareja en el hermano son **2.227**, repartidos en 247 tramos.
Los cuatro mayores son, los cuatro, las dos pruebas nuevas de verdad:

| tramo | bytes | qué es |
|---|---|---|
| 0x682A | 434 | el motor de la jabalina |
| 0x5A1B | 172 | el salto de la valla |
| 0x7AB3 | 159 | `MONTA_LA_VALLA`, el actor de dos papeles |
| 0x5AD7 | 109 | `EL_ATLETA_SE_LEVANTA`, después de derribar una |

**El salto de altura no está en esa lista, y ése es el dato**: su motor es
entero el del martillo del hermano. Lo demás son tramos pequeños, casi todos de
una o dos instrucciones sueltas donde cambia una dirección o una constante.

#### El salto de la valla

Mientras el atleta corre, el bit 1 de `0xE0C5` pide saltar. El salto dura diez
cuadros, contados en 0x5A34, y mientras dura la postura es la 13; al acabar, la
6. Entonces 0x5A5B compara la columna del atleta con la de la valla que le toca
y, si están a menos de ocho columnas, pone el bit 4 de `0xE028` o `0xE029`.

Ese bit es la caída: 0x5AA5 le pone la postura 14, le borra los cuatro bytes de
velocidad y le mete 0x14 cuadros de levantarse. **Derribar una valla no es una
colisión: es una comparación de columnas en un instante concreto.**

#### La valla se dibuja en dos papeles

Un actor normal monta su figura en el papel de 0xE230 y la sube de una vez. La
valla no cabe en una fila, así que 0x7AB3 monta la mitad de arriba en 0xE230 y
la de abajo en 0xE270, y las sube por separado, cada una a su fila de la tabla
de nombres. Es el único actor del cartucho que hace esto.

### La única cuenta de verdad

`CALCULA_EL_TIRO` (0x7D38) coge la velocidad de carrera y el ángulo y saca de
ahí el avance y la altura de cada cuadro, y al final la marca. Para eso hay tres
rutinas de aritmética escritas a mano, porque el Z80 no trae ninguna:

- `DIVIDE` (0x7E75), desplazando y restando;
- `MULTIPLICA` (0x7E93), desplazando y sumando;
- `PASA_A_BCD` (0x7EB7), que convierte un número binario a BCD doblándolo en
  BCD, bit a bit, para poder imprimirlo.

Y el seno sale de una tabla, `EL_SENO_DEL_ANGULO` (0x7E53): un byte por grado.
Nada de aproximaciones en tiempo real.

### Los puntos

`PUNTUA_EL_INTENTO` (0x4F36) convierte la marca en puntos, y la aritmética
cambia de signo según la prueba: los puntos salen de la diferencia entre la
marca y una referencia fija por prueba (`marca_de_referencia`, 0x5022). **En las
pruebas de tiempo la referencia está arriba** y se le resta la marca; **en las
de distancia está abajo** y es la marca la que le gana. Después se multiplica
por dieciséis, y en las pruebas impares se dobla otra vez.

### El cartucho no guarda pantallas: guarda guiones

Ninguna pantalla está dibujada en la ROM tal cual. Lo que hay son **guiones**, y
cuatro intérpretes distintos que los leen.

**El guion largo** (`GUION_LARGO`, 0x4CF2) es el gordo: un byte con el número de
órdenes y detrás las órdenes, cada una empezando por su tipo.

| tipo | qué hace |
|---|---|
| 0 | bytes a VRAM, con 0x11 como marca de racha (RLE) |
| 1 | tiras de glifos de la fuente, subidos como patrón |
| 2 | rótulos de letra grande |
| 3 | rellenos de un byte |
| 4+ | repetir un patrón de ocho bytes N veces |

**El guion corto** (`GUION_CORTO`, 0x4AFD) es para textos sueltos, como los del
menú. **El rótulo** (`LLENA_EL_PAPEL`, 0x4C4C) prepara un texto que después se
estira a letra grande. Y **la figura** (`MONTA_LA_FIGURA`, 0x79A5) expande la
descripción de un actor a códigos de carácter.

Las listas de decorado están emparejadas: las vallas y los 1500 metros comparten
la suya (0x655A) y la jabalina y la altura la otra (0x661F).

### Las letras grandes se fabrican

Un rótulo de letra grande no está dibujado en ningún sitio: se monta al vuelo.
`MONTA_UN_ROTULO` (0x4C32) copia los glifos **normales** de 8x8 a un papel en
0xE230, y luego `ESTIRA_LAS_LETRAS` (0x4C94) da **tres pasadas** que van sacando
los dos bits altos de cada byte y metiéndolos en el byte de ocho posiciones
antes.

Con eso una fila de ocho glifos da cuatro filas de patrón: la letra sale al
doble de tamaño sin ocupar el doble en la ROM.

### Escribir en el VDP sin que la interrupción lo pise

Hay cuatro rutinas dedicadas a esto, y todas hacen lo mismo (0x4DE5 y las de
debajo).

El problema: fijar una dirección en el VDP son **dos escrituras seguidas** al
puerto de control, y la interrupción también escribe en el VDP. Si se cuela
entre las dos, la dirección que queda puesta es la suya.

La solución no es prohibir la interrupción, sino **darse cuenta**: se borra
0xE01D, se fija la dirección, y se mira 0xE01D. Si la interrupción ha entrado
por en medio, lo habrá puesto, y entonces se repite. Es más barato que apagar y
encender las interrupciones en cada escritura, y no pierde ni un cuadro.

### El reproductor de sonido

Tres canales, once bytes de ficha cada uno, en 0xE160, 0xE16B y 0xE176:

| desplazamiento | qué es |
|---|---|
| +0 | cuenta de la nota |
| +1 | duración base |
| +2 | número de sonido |
| +3/+4 | puntero a la tira |
| +5 | octava |
| +6 | caída |
| +7 | volumen |
| +8 | cuenta de la caída |
| +9 | repeticiones que quedan |
| +0x0A | duración |

Lo interesante es **el número de sonido**, que lleva la información en sus bits
altos: el bit 7 dice que la nota va en un solo byte, el bit 6 que el canal 3 se
usa como ruido, y **los seis de abajo son la prioridad**. Un sonido no
interrumpe a otro de prioridad más alta.

Las tiras viven en `melodias` (0x6EAC): `0xFF` acaba y `0xFE` vuelve a empezar.
Los treinta y seis punteros están en 0x6E64, y un sonido de varias voces se
lleva entradas seguidas.

### Los actores

Un actor es una ficha de dieciséis bytes en RAM, y hay cuatro: 0xE120, 0xE130,
0xE140 y 0xE150.

| desplazamiento | qué es |
|---|---|
| +0 | banderas |
| +1 | cuenta |
| +2 | escalón |
| +6 | columna dentro de la figura |
| +7/+8 | dirección de VRAM |
| +9/+0A | la ficha que le releva |
| +0B | fila de la tabla de ajuste |
| +0C | columna calculada |
| +0D/+0E | la figura |
| +0F | cuántos caracteres se pintan |

Las cuatro fichas van **seguidas** en memoria, y de ahí sale el truco: el bit 2
de las banderas hace que el actor empuje al de delante y el bit 3 al de detrás,
sumando o restando 0x11 al puntero. Así el decorado se arrastra en cadena sin
que nadie lleve una lista de quién empuja a quién.

### El atleta son siete sprites

`FICHA_DEL_QUE_JUEGA` (0x7F51) y lo que hay debajo montan al corredor. No es un
sprite: son **siete**, y cada postura los coloca a mano. 0x7F85 sube a VRAM los
patrones que hagan falta y después escribe las siete filas de la tabla de
atributos, sumando a cada una la fila y la columna donde está el atleta.

Las posturas son dieciocho (0x713C), siete menos que en el cartucho hermano.

### Cómo leerlo

El listado se genera; no se edita a mano. Los comentarios viven aparte, en
`src/hyperolympic2.notes`, anclados a la dirección que describen.

Y aquí hay una cautela de más, porque **el 86,9 % de los comentarios de este
cartucho son idénticos a uno del hermano**: vienen portados, y un comentario
portado dice lo que hacía la instrucción *allí*. Dos guardianes lo vigilan, y
los dos han cazado algo de verdad:

- `tools/repasa_el_porte.py` comprueba que toda dirección citada exista aquí y
  que ninguna anotación nombre las pruebas del otro. Cazó nueve direcciones y
  una cabecera de bloque que hablaba del martillo.
- `tools/cifras_portadas.py` comprueba que, cuando un comentario es idéntico a
  uno del hermano, la instrucción que anota sea también la misma. Cazó los dos
  comentarios de 0x4389, que decían «32 sprites» cuando aquí son 26.

Está contado con detalle en [Empezar](POR-DENTRO.html).

## En el emulador

Leer el binario dice lo que el código **hace**. Hay cosas que solo dicen lo que
el código **vale** cuando corre, y para ésas está openMSX. Todo lo de esta
página está medido, y las tablas en crudo están en `medidas/`.

### La regla de la casa

Los guiones de `tools/omsx_*.tcl` **solo leen memoria**. La ROM no se toca en
ningún caso: no hay parches, ni bytes cambiados, ni ejecución forzada de nada.

La única excepción está declarada y es una medida, no una modificación:
`tools/omsx_prueba_n.tcl` para la máquina en 0x422E —justo después de que 0x4216
ponga la ronda y la prueba a 1— y escribe en 0xE016 el número de la prueba que
se quiere ver. 0xE016 es una variable del propio juego, y de ahí en adelante
corre el cartucho solo, con sus datos y su código. Lo que se ahorra es tener que
clasificarse en las tres pruebas anteriores para llegar a la cuarta.

### Las cuatro pruebas

Con eso se fotografiaron una a una (`medidas/pruebas.txt`, capturas en
`docs/imagenes/`):

| 0xE016 | rótulo que sale | récord que pinta |
|---|---|---|
| 1 | 110 HURDLERS | 12 SEC 93 |
| 2 | JAVELIN THROW | 96 M 72 |
| 3 | HIGH JUMP | 02 M 36 |
| 4 | 1500 METER | 03 min 31 |

Los cuatro récords coinciden byte a byte con la tabla de 0x517B, que INIT copia
a 0xE040: `00 12 93 / 00 96 72 / 00 02 36 / 00 03 31`. O sea que lo que se ve en
pantalla y lo que dice el binario son lo mismo, comprobado por los dos lados.

### La captura confirma la errata, pero no es la prueba

En la pantalla de la primera prueba se lee **110 HURDLERS**, con una R de más.
Una captura sola no demostraría nada: podría ser cosa del emulador, del
recorte o de la resolución.

La prueba está en los datos. El rótulo `rotulo_110_vallas` empieza en 0x64B1,
y detrás de su byte de cabecera lleva la tira de glifos

```
0A 01 01 00 0A 12 1E 1B 0E 16 0F 1B 1C 0A
```

y en la fuente del cartucho (0x6197) esos índices son ` 110 HURDLERS `. La
errata está escrita en la ROM. La captura solo enseña el resultado.

### El reloj está calculado para 60 Hz

`SUMA_AL_RELOJ` (0x56D7) suma al contador BCD de 0xE0A9-0xE0AB una vez por
cuadro, alternando 0x0167 y 0x0166. Si el byte de arriba son segundos y el de en
medio centésimas, eso es 1,67 y 1,66 centésimas: media **1,665**, que es un
sesentavo de segundo con cuatro cifras.

Es **la misma rutina** que la del cartucho hermano, y allí está medida corriendo
la prueba machacando el espacio y muestreando el contador una vez por segundo
emulado:

| máquina | Hz | reloj del juego por segundo real |
|---|---|---|
| Philips VG-8020 (PAL) | 50 | **0,8325 s** — se queda un 16,75 % corto |
| C-BIOS MSX1 JP (NTSC) | 60 | 0,9990 s — clavado |

Las dos cifras coinciden con la cuenta: 50 × 1,665 = 83,25 y 60 × 1,665 = 99,9.

**La consecuencia:** en un MSX europeo los tiempos que enseña el cartucho no son
segundos. Unas 110 vallas cronometradas en 13,00 por el juego han durado 15,6
segundos de verdad. Las marcas de clasificación de 0x500A y los récords del
mundo de 0x517B están pensados para la máquina japonesa.

**Y cuidado con leerlo al revés.** Eso es un *periodo*, no una *velocidad*: el
juego no va más despacio en Europa —el atleta corre a la velocidad de pantalla
que le permitan los 50 Hz—, lo que pasa es que **el cronómetro cuenta corto**.
Son dos afirmaciones distintas y solo una está medida.

### El menú

Cuatro líneas, las mismas que en el cartucho hermano: un jugador o dos, y
joystick o teclado. La que se elija deja en 0xE01B un número del 1 al 4, y de
ahí salen el número de jugadores (0xE010) y el mando (0xE004).

### Cómo repetirlo

```sh
PRUEBA=3 openmsx -machine Philips_VG_8020 -cart hyperolympic2.rom \
        -script tools/omsx_prueba_n.tcl
openmsx -machine Philips_VG_8020 -cart hyperolympic2.rom \
        -script tools/omsx_pruebas.tcl
```

El segundo hace las cuatro capturas de una pasada, y también la del título. Las
tablas y los PNG que salen se quedan en `work/omsx/`. Los que están en
`medidas/` y en `docs/imagenes/` son los que se usaron para escribir esto.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**29** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Hyper Olympic 1](https://antxiko.github.io/HyperOlympic1-disassembly/es/) | 124 | 2.194 | `SUBE_LOS_PATRONES` (0x7F9B) |
| [Konami's Tennis](https://antxiko.github.io/KonamisTennis-disassembly/es/) | 22 | 312 | `COPIA_VRAM_A_VRAM` (0x4C00) = `replica_vram` |
| [Konami's Golf](https://antxiko.github.io/KonamisGolf-disassembly/es/) | 19 | 227 | `COPIA_VRAM_A_VRAM` (0x4C00) = `replica_los_tercios` |
| [Konami's Baseball](https://antxiko.github.io/KonamisBaseball-disassembly/es/) | 18 | 209 | `COPIA_VRAM_A_VRAM` (0x4C00) = `replica_el_tercio_en_los_otros_dos` |
| [Hyper Sports 1](https://antxiko.github.io/HyperSports1-disassembly/es/) | 9 | 105 | `MONTA_UN_CANAL` (0x6C3D) = `SUMA_BONUS_7BE3` |
| [Konami’s Mahjong Dojo](https://antxiko.github.io/KonamisMahjongDojo-disassembly/es/) | 5 | 122 | `NOTA_DE_UN_BYTE` (0x6DE6) = `lee_una_nota_de_musica` |
| [Road Fighter](https://antxiko.github.io/RoadFighter-disassembly/es/) | 5 | 52 | `TOCA_LA_NOTA_DE_UN_BYTE` (0x6E36) |
| [Yie Ar Kung-Fu](https://antxiko.github.io/YieArKungFu-disassembly/es/) | 5 | 40 | `ADELANTA_LA_CAIDA` (0x6DD2) = `apaga_poco_a_poco_si_no` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
