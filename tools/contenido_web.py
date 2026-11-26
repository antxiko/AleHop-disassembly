#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Ale Hop!'
EDITOR = ''
ANIO = 1988
REPOSITORIO = 'https://github.com/antxiko/AleHop-disassembly'

ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,640px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n'
MAPA_PRESENTACION = 16384
REPO = 'https://github.com/antxiko/AleHop-disassembly'

PIE_LEGAL = {'es': 'Trabajo de documentación y preservación sobre un juego de 1988. El código y los gráficos son de sus autores y de Topo Soft. La imagen de cinta no se distribuye.', 'en': 'Documentation and preservation work on a 1988 game. The code and artwork belong to their authors and to Topo Soft. The tape image is not distributed.'}

PORTADA = {
    'es': dict(
        titulo='Ale Hop! (1988) — desensamblado comentado',
        claim='Una cinta de cassette de 1988, desmontada instrucción a instrucción. <b>Los 42.645 bytes del juego están explicados</b>.',
        ficha=['Topo Soft · <b>1988</b>', 'Programa <b>Alberto L. Navarro</b>', 'Gráficos <b>LuigiLopez</b>', 'MSX1 · <b>48K</b>'],
        h_num='El juego en cifras',
        cifras=[("100%", "del binario explicado"),
                ("57", "rutinas identificadas"),
                ("6", "mapas de nivel"),
                ("4.588", "bytes de código"),
                ("38.057", "bytes de datos"),
                ("0", "bytes sin identificar")],
        pie_leg='Trabajo de documentación y preservación sobre un juego de 1988. El código y los gráficos son de sus autores y de Topo Soft. La imagen de cinta no se distribuye.',
        nota_num="Que solo el 10,8% sea código no significa que falte nada: este juego es <b style='color:var(--tinta);font-weight:400'>89% datos</b>. Los gráficos, seis tiras de nivel de 256 columnas cada una y sus fondos de parallax.",
    ),
    'en': dict(
        titulo='Ale Hop! (1988) — a commented disassembly',
        claim='A 1988 cassette tape, taken apart one instruction at a time. <b>All 42,645 bytes of the game are accounted for</b>.',
        ficha=['Topo Soft · <b>1988</b>', 'Code <b>Alberto L. Navarro</b>', 'Graphics <b>LuigiLopez</b>', 'MSX1 · <b>48K</b>'],
        h_num='The game in numbers',
        cifras=[("100%", "of the binary accounted for"),
                ("57", "routines identified"),
                ("6", "level maps"),
                ("4,588", "bytes of code"),
                ("38,057", "bytes of data"),
                ("0", "bytes unidentified")],
        pie_leg='Documentation and preservation work on a 1988 game. The code and artwork belong to their authors and to Topo Soft. The tape image is not distributed.',
        nota_num="Only 10.8% being code doesn't mean anything is missing: this game is <b style='color:var(--tinta);font-weight:400'>89% data</b>. The graphics, six level strips of 256 columns each and their parallax backgrounds.",
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'The six levels', 'Los seis niveles',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the tape and the code',
      'empezar, la cinta y el c&oacute;digo'),
     ('DEAD-BYTES.html', 'BYTES-MUERTOS.html', 'The 135 bytes that never execute', 'Los 135 bytes que no se ejecutan nunca',
      'inside the game block there are four stretches that disassemble as',
      'dentro del bloque del juego hay cuatro trozos que desensamblan como c&#243;digo')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
    'THE-TAPE.html': 'UNDER-THE-HOOD.html',
    'LA-CINTA.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'mensaje-final.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = []
