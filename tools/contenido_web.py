#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Hyper Olympic 2'
EDITOR = 'Konami'
ANIO = 1984
REPOSITORIO = 'https://github.com/antxiko/HyperOlympic2-disassembly'

CODIGO = 9872
COMUN = '83,4'
DATOS = 6512
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
PRUEBAS = 4
RUTINAS = 647

PIE_LEGAL = {'es': '<em>Hyper Olympic 2</em> lo publico Konami para MSX; su numero de catalogo es RC-711 y son 16 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.', 'en': '<em>Hyper Olympic 2</em> was published by Konami for the MSX; its catalogue number is RC-711 and it is 16 KB. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed.'}

PORTADA = {
    'es': dict(
        titulo='Hyper Olympic 2 — desensamblado comentado',
        claim='Cuatro pruebas nuevas sobre el programa del cartucho anterior: el 83,4 % de sus instrucciones están aquí, y el motor que allí hacía girar el martillo es el que aquí levanta al saltador de altura. Lo propio de éste cabe en 2.227 bytes — y en el rótulo de la primera prueba, que dice HURDLERS.',
        ficha=['Konami · <b>© Konami 1984</b>', 'Cartucho <b>RC-711</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>f254764f…</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('647', 'rutinas identificadas'), ('83,4 %', 'de instrucciones del hermano'), ('9.872', 'bytes de código'), ('6.512', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ninguna ilustración.</b> Las pantallas son capturas del cartucho corriendo en openMSX, tomadas por un guion que solo cambia el número de prueba que el propio juego usa como índice; el logotipo y la hoja de la fuente están <b>dibujados desde los bytes de la ROM</b>, ejecutando en Python el mismo intérprete de guiones que ejecuta el Z80. El listado y las cifras salen del binario y se reproducen con <code>make</code>.',
    ),
    'en': dict(
        titulo='Hyper Olympic 2 — a commented disassembly',
        claim="Four new events on top of the previous cartridge's program: 83.4 % of its instructions are here, and the motor that span the hammer over there is the one that lifts the high jumper here. What belongs to this one fits in 2,227 bytes — and in the first event's label, which reads HURDLERS.",
        ficha=['Konami · <b>© Konami 1984</b>', 'An <b>RC-711</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>f254764f…</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('647', 'routines identified'), ('83.4%', 'of instructions from the sibling'), ('9,872', 'bytes of code'), ('6,512', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso='<b>There is not one illustration here.</b> The screens are captures of the cartridge running in openMSX, taken by a script that only changes the event number the game itself uses as an index; the logo and the font sheet are <b>drawn from the bytes of the ROM</b>, by running in Python the same script interpreter the Z80 runs. The listing and the numbers come from the binary and are reproducible with <code>make</code>.',
    ),
}

PAGINAS = [
    [('COMPARISON-TRACK-AND-FIELD.html', 'COMPARATIVA-TRACK-AND-FIELD.html', 'The two builds of each cartridge: HYPER OLYMPIC and TRACK &amp; FIELD', 'Las dos compilaciones de cada cartucho: HYPER OLYMPIC y TRACK &amp; FIELD',
      'two different 16,384-byte dumps circulate for Hyper Olympic 1 (RC-710) and',
      'de Hyper Olympic 1 (RC-710) y de Hyper Olympic 2 (RC-711) circulan'),
     ('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'ho2_rotulo_A.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('titulo.png',
  'La pantalla del título, con el logotipo que monta el guion de <code>pantalla_del_menu</code> y '
  'las cuatro líneas del menú. La que se elija deja en 0xE01B un número del 1 al 4, y de ahí salen '
  'el número de jugadores y el mando',
  'The title screen, with the logo assembled by the <code>pantalla_del_menu</code> script and the '
  'four menu lines. Whichever you pick leaves a number from 1 to 4 in 0xE01B, and from that come '
  'the number of players and the controller'),
 ('prueba1-110vallas.png',
  'Prueba 1, las 110 vallas, con el récord de 12 SEC 93 y la errata del rótulo a la vista. Es una '
  'carrera normal más el salto de 0x5A1B: diez cuadros de postura 13 y una comparación de columnas '
  'al final',
  "Event 1, the 110 hurdles, with the 12 SEC 93 record and the label's typo in plain sight. It is "
  'an ordinary race plus the jump at 0x5A1B: ten frames of pose 13 and a comparison of columns at '
  'the end'),
 ('prueba2-jabalina.png',
  'Prueba 2, el lanzamiento de jabalina, con 96 M 72. La carrera es la misma rutina que la de las '
  'vallas; el vuelo sale de la única cuenta de verdad del cartucho, y el patrón que se sube cambia '
  'con la inclinación',
  'Event 2, the javelin throw, with 96 M 72. The run-up is the very routine used by the hurdles; '
  'the flight comes out of the only real piece of arithmetic in the cartridge, and the pattern '
  'uploaded changes with the angle'),
 ('prueba3-altura.png',
  'Prueba 3, el salto de altura, con 02 M 36. El motor (0x6A2C) es el que en el cartucho anterior '
  'hacía girar el martillo: se toma impulso, se marca el ángulo con el botón y se suelta',
  'Event 3, the high jump, with 02 M 36. The motor (0x6A2C) is the one that span the hammer in the '
  'previous cartridge: wind up, mark the angle with the button and let go'),
 ('prueba4-1500m.png',
  'Prueba 4, los 1500 metros, con 03 min 31. Reaprovecha entera la lista de decorados y el '
  'marcador de las 110 vallas, y solo cambia el rótulo de la pizarra',
  "Event 4, the 1500 metres, with 03 min 31. It reuses the 110 hurdles' scenery list and "
  'scoreboard whole, and only the label on the board changes'),
 ('fuente.png',
  'Los 51 glifos de la fuente, dibujados desde la ROM por <code>tools/graficos.py</code>. Se ve de '
  'un vistazo lo que el listado afirma: no hay X ni Z, y la Q está al final, fuera del alfabeto. '
  'Son byte a byte los mismos 408 bytes que en el cartucho anterior',
  'The 51 glyphs of the font, drawn straight from the ROM by <code>tools/graficos.py</code>. You '
  'can see at a glance what the listing claims: there is no X and no Z, and the Q sits at the end, '
  'outside the alphabet. They are byte for byte the same 408 bytes as in the previous cartridge')]
