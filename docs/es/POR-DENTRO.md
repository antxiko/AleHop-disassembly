# Por dentro

## Empezar

### Solo leer

Los listados de `src/*.asm` están comentados y no hace falta compilar nada para
leerlos. Por dónde entrar, según lo que te interese:

| quiero ver... | mira |
|---|---|
| Cómo arranca el juego | `alehop_game_nucleo.asm`, en 0xC000 |
| El motor: física, colisión, scroll | `alehop_game_extra.asm` |
| El reproductor de música | `alehop_game_sonido.asm` |
| El cargador turbo de cinta | `alehop_slots.asm` |
| Los mapas y los gráficos | `alehop_game_datos.asm` |

### Reconstruirlo

```sh
make
```

Eso extrae la cinta, traza el código, regenera los cinco listados del juego más
los otros tres módulos, y los verifica. En verde significa cuatro cosas:

1. Cada listado vuelve a ensamblar al binario original **byte a byte**.
2. Los cinco trozos del juego, concatenados en orden de carga, dan el bloque
   turbo entero.
3. Ninguna zona de datos se ha colado como código.
4. **No queda ni un byte sin explicar** de los 42645.

Y luego pasan los 36 tests.

Hace falta:

- `python3`
- `pasmo` — para ensamblar (`brew install pasmo`)
- `z80dasm` — para desensamblar
- `openmsx` — solo para la parte de emulador

**La cinta `.tsx` no se distribuye** con el repositorio. Sin ella, `make` avisa
de lo que no puede hacer en vez de fingir que ha ido bien.

### Las imágenes

```sh
make imagenes
```

Dibuja los seis niveles a partir de los datos del juego: la tira completa de
cada uno (2048x64) y una pantalla de verdad con sus tres bandas. No son
capturas: se generan descomprimiendo los gráficos y montando los mapas, que es
la mejor prueba de que el formato está bien entendido.

#### Como salen los bloques de datos

Cada rango de datos declarado en las notas sale como un bloque aparte: su
cabecera diciendo para que sirve, su etiqueta y el volcado alineado a su primer
byte. Una linea opcional le da al bloque la anchura de fila de su estructura
real, y eso es lo que hace legibles los niveles en el propio listado: 32 bytes
por fila, que son justo las 32 columnas que ve la camara, asi que cada linea es
una pantalla entera de esa fila de la tira. La presentacion, la intro, el
marcador y la pantalla de titulo salen igual -una fila de la pantalla por
linea-, los sprites fijos de cuatro en cuatro -un registro de atributos cada
uno- y la tabla de graficos en parejas defw: origen y destino de video al lado.

### El emulador

```sh
ALEHOP_TSX="$PWD/alehop.tsx" ALEHOP_OUT="$PWD/dump" \
  openmsx -machine Philips_VG_8020-20 -script tools/omsx_load.tcl
```

Carga la cinta original usando **el propio cargador del juego como
decodificador** y vuelca la RAM en cada etapa. Es lo que produce
`dump/full_recolocado.bin`, la imagen de 64 KB sobre la que se traza el código:
las direcciones solo significan algo cuando el juego ya está recolocado en
memoria.

Para verlo jugar y hacer capturas:

```sh
ALEHOP_TSX="$PWD/build/alehop_rebuild.tsx" ALEHOP_OUT="$PWD/build/capturas" \
  openmsx -machine Philips_VG_8020-20 -script tools/omsx_juega.tcl
```

Tarda unos siete minutos de tiempo emulado en cargar, igual que en 1988.

### Modificar el juego

Los comentarios van en `src/*.notes`, anclados a dirección para que sobrevivan a
que se vuelva a trazar todo; los `.asm` se generan a partir de ahí, así que un
comentario escrito en un `.asm` se pierde en el siguiente trazado.

Para tocar el código en sí, edita el `.asm` y luego:

```sh
python3 tools/build_tape.py build build/mi_alehop.tsx
```

Eso ensambla, reconstruye los bloques con sus cabeceras y checksums, y produce
una cinta cargable. Mientras `make` siga en verde antes de tocar nada, cualquier
cambio de comportamiento se puede atribuir a lo que hayas cambiado y no a un
error de lectura del binario.

## La cinta

*Ale Hop!* se distribuyó en cassette. El fichero preservado es un **TSX**, un
formato pensado para MSX que guarda los bloques de la cinta ya desmodulados, no
el audio: los bytes se leen exactamente, sin margen de error de conversión.

Son 60680 bytes en 12 bloques. Tres son metadatos, uno es el catálogo, y los
ocho restantes contienen el juego.

### Lo que trae

| bloque | qué es | tamaño |
|---|---|---|
| 4-5 | `ALEHOP` — el cargador BASIC, en texto | 256 B |
| 6-7 | `TOPO` — el logo de Topo Soft | 4254 B |
| 8-9 | `SLOTS` — buscador de RAM y cargador turbo | 753 B |
| 10 | Bloque turbo 1: la pantalla de portada | 12388 B |
| 11 | Bloque turbo 2: **el juego entero** | 42645 B |

Los tres primeros ficheros viajan en bloques **KCS**, el formato estándar del
MSX: lento y con cabecera. Los dos últimos son **bloques turbo**, que es donde
Topo Soft se salía de lo normal.

### El formato turbo

Un bloque turbo es sencillísimo una vez que se sabe:

```
[0x00] [ ......... datos ......... ] [checksum]
```

Un byte de sincronismo a cero, los datos, y un byte de checksum elegido para que
el **XOR de todo el bloque dé cero**. Está comprobado sobre los dos bloques, y
es un test del proyecto.

Lo que lo hace rápido no es el formato sino cómo se lee: el cargador de SLOTS no
usa la rutina de cassette del BIOS, sino que mide a mano la anchura de los
pulsos leyendo el bit 7 del puerto 0xA2. Así puede apurar mucho más la
velocidad.

### La cadena de carga

Al teclear `RUN"CAS:"` se pone en marcha una secuencia de cinco etapas.
Verificada en el emulador con un breakpoint en cada una: se alcanzan todas, en
orden, en 435 segundos de tiempo emulado (los siete minutos largos de cinta que
recordará cualquiera que jugase en la época).

```
0x9470  TOPO      El logo de Topo Soft mientras carga el resto
0xC58F  SLOTS     Busca RAM en todos los slots y se recoloca a sí mismo
0x88B8  turbo 1   Carga la portada y la ejecuta: se vuelca a la VRAM y vuelve
0x0000  turbo 2   Carga el juego entero... en la página 0
        Recoloca tres trozos a RAM alta y parchea seis vectores
0xC000  El juego arranca
```

### Lo raro: cargar encima de la ROM

Un MSX de 64 KB no tiene 64 KB a mano. La memoria se ve por ventanas de 16 KB
llamadas páginas, y la de abajo —la página 0, de 0x0000 a 0x3FFF— la ocupa
normalmente la ROM del BIOS. La RAM está debajo, pero tapada.

Lo habitual en un juego de cinta es no meterse ahí y cargar a partir de 0x4000.
*Ale Hop!* hace lo contrario: mete los 42645 bytes **en la página 0**, encima de
donde está el BIOS. Para poder hacerlo tiene que localizar primero esa RAM y
saber conmutarla, que es justo el trabajo del buscador de SLOTS: prueba los 4
slots primarios por 4 secundarios escribiendo y releyendo, y anota **dos**
configuraciones de memoria, la normal y la de todo-RAM, para poder alternar
entre ellas durante la partida.

Una vez cargado, mueve tres trozos con `LDIR`:

| de (carga) | a (ejecución) | bytes | qué es |
|---|---|---|---|
| 0x8A41 | 0xB000 | 2201 | El reproductor de sonido |
| 0x92DA | 0xBD00 | 2112 | El núcleo y la pantalla de título |
| 0x9B1A | 0xD000 | 2938 | El motor del juego |

Y lo que queda abajo —35393 bytes de gráficos y mapas— **se vuelve a tapar con
la ROM**. El juego corre con el BIOS puesto, para poder llamarlo, y solo destapa
la RAM de debajo un instante cada vez que carga un nivel, entre un
`call 0xF00F` y un `call 0xF000`.

Esa es la razón de que el desensamblado no sea un listado sino cinco: cada trozo
se ensambla con el `org` de donde se ejecuta de verdad, y concatenados en el
orden de la cinta dan el bloque original byte a byte.

### Ida y vuelta

El formato está entendido del todo, y hay dos pruebas:

1. `tools/tsx_parse.py` + `tools/tsx_build.py` desmontan y vuelven a montar el
   TSX con el **mismo sha256**. No queda ni un byte del contenedor sin
   interpretar.
2. `tools/build_tape.py` ensambla los `.asm` comentados, reconstruye los bloques
   con sus cabeceras y checksums, y produce una cinta **idéntica a la original**
   (`499d74c7...`). Esa cinta carga en openMSX y el juego funciona.

Lo segundo es lo que hace útil el desensamblado: si se cambia algo en el código,
se puede volver a una cinta que arranca.

## El código por dentro

Los 42645 bytes del bloque del juego se reparten así:

| | bytes | |
|---|---|---|
| Código trazado | 4588 | 10,8 % |
| Datos identificados | 38057 | 89,2 % |
| **Sin explicar** | **0** | |

Que solo el 10,8 % sea código no significa que falte desensamblar: significa que
*Ale Hop!* es, sobre todo, gráficos. Un juego de MSX de esta época cabe en muy
pocas instrucciones; lo que ocupa son los dibujos.

### Cinco listados, no uno

El cargador recoloca tres trozos antes de arrancar el juego, así que las
direcciones de la cinta y las de ejecución no coinciden. Para que el listado se
lea con las direcciones **de verdad** y aun así reensamble al binario original,
el juego se parte en cinco módulos:

| listado | se ejecuta en | en la cinta | bytes |
|---|---|---|---|
| `alehop_game_datos.asm` | 0x0000 | 0x00000 | 35393 |
| `alehop_game_sonido.asm` | 0xB000 | 0x08A41 | 2201 |
| `alehop_game_nucleo.asm` | 0xBD00 | 0x092DA | 2112 |
| `alehop_game_extra.asm` | 0xD000 | 0x09B1A | 2938 |
| `alehop_game_cola.asm` | 0xA694 | 0x0A694 | 1 |

Concatenados en ese orden dan los 42645 bytes exactos. Lo hace
`tools/split_trace.py` y lo comprueba un test.

### Cómo convive con la ROM

El juego arranca en 0xC000 y lo primero que hace, después de poner la pila, es
configurar la memoria con tres llamadas a un conmutador de slots que el cargador
le ha dejado en 0xF000:

```
ld sp,0xF37F
ld (0xC52E),a      ; 0 = arranque normal, distinto = fin de partida
call 0xF000        ; página 0 -> ROM del BIOS
call 0xF014        ; página 1 -> RAM
call 0xF019        ; página 2 -> RAM
```

Ese conmutador tiene **seis puntos de entrada** que hacen lo mismo con
parámetros distintos: tres ponen una página en la configuración del BASIC y tres
en la de todo-RAM, cubriendo las páginas 0, 1 y 2.

La consecuencia práctica, y conviene tenerla presente al leer el listado: **toda
dirección por debajo de 0x4000 que aparezca en un `CALL` o un `JP` es el BIOS**,
no datos del juego. Los 35 KB de gráficos que hay ahí debajo solo son visibles
dentro del cargador de nivel.

### La rutina de frame

El motor no tiene un bucle principal al uso, sino una **máscara de tareas** de
16 bits en 0xDB69. La rutina de frame espera al retrazo y luego consulta bit a
bit:

```
ld ix,0xDB69
halt
bit 7,(ix+0) / call nz,VUELCA_MAPA
bit 6,(ix+0) / call nz,VUELCA_FONDO
bit 5,(ix+0) / call nz,ANIMA_CASILLAS
bit 4,(ix+0) / call nz,APLICA_VELOCIDAD
bit 3,(ix+0) / call nz,AVANZA_CAMARA
bit 2,(ix+0) / call nz,APLICA_ALTURA
bit 1,(ix+0) / call nz,PATRON_SEGUN_FRAME
bit 0,(ix+0) / call nz,PINTA_JUGADOR
bit 7,(ix+1) / call nz,COLISION
bit 6,(ix+1) / call nz,SALTO
bit 5,(ix+1) / call nz,CUENTA_ATRAS
```

Cambiando la máscara se cambia el estado del juego sin tocar el flujo: 0xE0FF
cuando se juega normal, y valores más pequeños cuando el jugador está muriendo o
la fase está terminando. El bucle principal la repone en cada vuelta:

```
BUCLE_PRINCIPAL:
    ld sp,0xF37F        ; la pila se repone: los manejadores de colisión saltan sin limpiarla
    call FRAME
    ld hl,0xE0FF
    ld (0xDB69),hl
    jr BUCLE_PRINCIPAL
```

### La interrupción rápida

El juego engancha su rutina en **H.TIMI** (0xFD9F), el hook que el BIOS llama en
cada interrupción de vídeo. Pero no vuelve por donde debería:

```
in a,(0x99)         ; acepta la interrupción del VDP
pop hl              ; TIRA la dirección de retorno al manejador del BIOS
di
ld hl,0xDB75
inc (hl)            ; contador de frames
call SONIDO_FRAME
pop ix / pop iy / pop af / pop bc / pop de / pop hl
ex af,af' / exx
pop af / pop bc / pop de / pop hl
ei
ret
```

Descarta la vuelta al BIOS y desapila a mano los registros que el BIOS acababa
de guardar. Así se ahorra el resto de la rutina de interrupción del sistema, que
en un juego que va justo de tiempo es mucho. Hay tres copias de este mismo
esqueleto en el binario: la del título, la de la partida, y una tercera que no
se usa.

### El sonido

Cada uno de los tres canales del PSG tiene un bloque de estado de **46 bytes**
(el propio código lo dice: `ld de,0x002E`), con el puntero a su melodía por
duplicado —uno avanza y el otro sirve para repetir—, la duración pendiente, el
volumen, el periodo y unos ajustes que se suman cada frame. Esos ajustes son
dos envolventes por software: una de volumen con dos fases y otra de periodo
con tres, cada una con sus pasos, su incremento con signo y su espera. No son
vibrato: se recorren una sola vez, y solo volverian a empezar si el comando
0x8A encendiera sus bits, algo que en la musica de la portada no pasa —el
unico 0x8A de las tres voces lleva un 0—.

La melodía es un flujo de bytes: por debajo de 0x80 son notas, y de 0x80 para
arriba son comandos que se despachan por una tabla de saltos de **12 entradas**
en 0xB486.

Los tres canales escriben en un búfer de sombra de 11 bytes en 0xB4A0, con el
mismo orden que los registros del chip, y una sola rutina los vuelca todos de
golpe al final del frame.

El reproductor no parece código escrito para este juego, sino una biblioteca
metida dentro. La pista está en el binario: trae **su propio gestor de
interrupción**, listo para engancharse al sistema, y el juego no lo usa nunca
porque tiene el suyo.

### Los gráficos

Van comprimidos con un **RLE de tokens de 16 bits**:

```
0xFFFF        fin del bloque
bit 15 a 1    repetir el byte siguiente (n & 0x7FFF) veces
bit 15 a 0    copiar n bytes literales
```

Son 11 bloques que descomprimen a 2048 bytes exactos cada uno —un tercio de
pantalla de patrones o de color, o los patrones de los sprites— y que encadenan
sin un solo byte de hueco desde 0x4800 hasta 0x884D.

Hay **dos juegos de gráficos**, uno para el juego y otro para la presentación,
que comparten el tercer tercio y los sprites. Las tablas están en 0xDB17 y
0xDB35, y son listas de pares (origen comprimido, destino en VRAM) terminadas en
0x0000.

## Cómo se hizo

<div class="n"><p>Se usó el propio cargador del juego como decodificador: en vez de reimplementar el formato turbo de Topo Soft, la cinta original se carga en openMSX y se vuelca la RAM en cada etapa. Lo que sale es exactamente lo que el juego ve en memoria, y coincide byte a byte con lo extraído del fichero de cinta.</p><p>A partir de ahí el código se traza siguiendo el flujo desde los puntos de entrada, nunca desensamblando en línea recta: 35 KB de gráficos leídos como instrucciones desalinean todo lo que venga detrás. Las zonas que se saben de datos se declaran prohibidas, porque una sola semilla mala mete al trazador en los dibujos e infla la cobertura con basura.</p><p>El resultado lo vigilan dos controles distintos. La <b>reproducibilidad</b>: cada listado reensambla al binario original, byte a byte. Y el <b>presupuesto</b>: cada byte tiene que ser o código trazado o un rango de datos con nombre en las notas. El segundo existe porque el primero no ve los errores de interpretación: si unos gráficos se marcan como código, los bytes siguen saliendo idénticos y el que miente es el listado.</p></div>
