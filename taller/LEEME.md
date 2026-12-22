# Taller de historias animadas

Guía para hacer cada capítulo (vertical 1080×1920, 30 cuadros por segundo, más de 60 segundos).

1. Guion: `guiones/serie-N.md`. `voz.py` crea la voz (con marcas de tiempo por letra).
2. `dibujos.js`: personajes y lugares. `base.js`: cámara, subtítulos y cierre «SÍGUEME». `escN.js`: escenas de un capítulo, atadas a las palabras con `at('palabra', segundo_mínimo)`.
3. `armar.sh N`: prepara y saca una hoja de muestra. `hacer.sh N`: monta el capítulo completo. Las rutas apuntan a `/home/user/mis-videos/`; la música está en `musica/`.
4. Revisar siempre: hoja de imágenes, volumen −14 LUFS, pico ≤ −1 dBTP, y que se oiga la última frase. No usar `loudnorm` en una sola pasada sobre la voz: se come los últimos segundos. Usar ganancia fija y limitador.
5. Cierre: «Sígueme para ver el siguiente capítulo»; en el último, «Sígueme para más historias».
6. La descripción lleva: historia de ficción, voz hecha con IA y el crédito de la música (`musica/CREDITOS.tsv`).

Tipografía Montserrat (licencia SIL OFL). Música de Kevin MacLeod (CC BY 4.0).
