# Taller de historias animadas

Guía para hacer cada capítulo (vertical 1080×1920, 30 cuadros por segundo, más de 60 segundos).

1. Guion: `guiones/serie-N.md`. `voz.py` crea la voz (con marcas de tiempo por letra).
2. `dibujos.js`: personajes y lugares. `base.js`: cámara, subtítulos y cierre «SÍGUEME». `escN.js`: escenas de un capítulo, atadas a las palabras con `at('palabra', segundo_mínimo)`.
3. `armar.sh N`: prepara y saca una hoja de muestra. `hacer.sh N`: monta el capítulo completo. Las rutas apuntan a `/home/user/mis-videos/`; la música está en `musica/`.
4. Revisar siempre: hoja de imágenes, volumen −14 LUFS, pico ≤ −1 dBTP, y que se oiga la última frase. No usar `loudnorm` en una sola pasada sobre la voz: se come los últimos segundos. Usar ganancia fija y limitador.
5. Cierre: «Sígueme para ver el siguiente capítulo»; en el último, «Sígueme para más historias».
6. La descripción lleva: historia de ficción, voz hecha con IA y el crédito de la música (`musica/CREDITOS.tsv`).

Tipografía Montserrat (licencia SIL OFL). Música de Kevin MacLeod (CC BY 4.0).

## Estilo nuevo (el que quiere el usuario desde el 22-12-2026, para TikTok y YouTube): carpeta `guerra/`

Muñecos de cabeza redonda en escenarios con profundidad, cámara siempre en movimiento, cambios de escena con barrido borroso y subtítulos blancos de 1 o 2 palabras. Es código propio; de la plantilla Curiosidades Animadas no se copia nada, porque su versión gratis solo permite sus 5 ideas.

1. `voz.py N` hace la voz (Brian) del capítulo N de `guiones/segunda-guerra.md`.
2. Copiar `mapa.js` a `segunda-guerra-capN/obra/`. Escribir `escN.js` (ver `esc1.js`): una escena cada 1,5–3 s, con lugares nuevos.
3. `armar.sh N` saca la hoja de muestra. En la carpeta `obra`: `audio3.py sonN.py` (música propia y volumen), `node render.js` y `bash unir.sh`.
4. `mont.ttf` está en `taller/`. Sin sangre, sin símbolos nazis; las mentiras se marcan como mentiras. Datos comprobados, con sus enlaces en la descripción.

## Cortos (20 a 30 segundos)

El 22 de diciembre de 2026 el usuario pidió videos cortos para conseguir seguidores. El texto va en `guiones/cortos.md`.
Pasos, con NOMBRE = el título del corto: `voz_corto.py NOMBRE`, un `mapa.js` con `const MAPA={};`, `prep2.py`, escribir `lugares_NOMBRE.js`, `esc_NOMBRE.js` y `son_NOMBRE.py`, `armar_corto.sh NOMBRE`, `audio3.py son_NOMBRE.py`, `render.js` y `unir.sh`.

Regla del usuario (22 de diciembre de 2026): en la descripción NO se pone «Voz creada con inteligencia artificial. Dibujos y música propios.» La etiqueta de IA de cada red se deja encendida, y los créditos de música, mapas o fotos de otras personas sí se ponen.

### Corto de suspenso (`chapo`)

Igual que los demás cortos, con dos cambios: `voz_drama.py voz.mp3 align.json carpeta 1.14 .42` quita las etiquetas de actuación de los tiempos y recorta silencios (la voz original está en `guerra/voz_chapo/`), y la mezcla se hace con `audio_drama.py son_chapo.py`. En `lugares_chapo.js` están los efectos de tensión: `oscuro`, `rayo`, `alarma`, `flash`, `golpeC` y `tit`.

### Cortos con voces de personajes

`voz_dialogo.py dialogo.json carpeta_obra carpeta_tomas` graba cada línea con la voz de su personaje, une todo y deja en `mapa.js` quién habla en cada momento (`QUIEN`). En las escenas, `habla('nombre')` mueve la boca solo a ese personaje y `colSub` da color a sus subtítulos.

### Portadas

`portada.js` saca la portada de cada corto de una escena sin rótulos (las imágenes están en `portadas/`). Va en los 4 primeros cuadros del vídeo, porque TikTok coge de ahí la portada.
