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

## Estilo 3D de película (pedido por el usuario el 22-12-2026): carpeta `cine3d/`

Barcos, aviones, mar, nubes y personas en 3D realista, hechos por código con Blender (módulo `bpy`). El usuario mandó como muestra una grabación de un documental animado en 3D; se imita el género, no se usa material de otros canales.

1. Preparar: `uv venv b3 --python 3.13 && uv pip install -p b3/bin/python bpy numba pillow` y `export CIELOS=/ruta/cielos`. Cielos (una vez): `b3/bin/python cielos.py $CIELOS 5120`.
2. Guion en `guiones/cortos.md`; voz con `cortos/voz.py N CARPETA`.
3. `lib3d.py` (cámara, mar, humo, B-25, portaaviones, gente, edificios) y `lib3d2.py` (noche, submarino, corbeta, hidroavión, interior, bajo el agua). `escenasN.py CARPETA escenas [m]` dibuja; con `m` saca una muestra rápida de un cuadro. `CORTES` tiene el segundo en que empieza cada escena.
4. `audio.py N` (dentro de la carpeta de la voz) hace la mezcla con ambiente. `montar.py N VOZ CUADROS SALIDA.mp4` pasa de 15 a 30 cuadros por segundo, agrega color, títulos y subtítulos.
5. Si se repite una escena, borrar su `cNN.mp4` en la carpeta de cuadros. No editar `lib3d.py` mientras se dibuja.
6. Calidad final: Full HD real (1080x1920), cielos de 8192 px (`CIELOS`) y personas de `cuerpo.py` (cara, manos, botas y ropa con pliegues). Con `g.5` se saca un cuadro a tamaño final. Un video tarda entre 6 y 7 horas con 4 núcleos (4 escenas a la vez).

`cortos/` tiene la versión en dibujo animado de los mismos dos temas (`armar.sh N CARPETA video`).
