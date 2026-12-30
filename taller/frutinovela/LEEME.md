# Frutinovela «Pasión Madura»: 3D con Blender (`bpy`), 1080×1920 real, 24 cuadros por segundo

Preparar: `python3 -m venv v && v/bin/pip install bpy pillow numpy` (Python 3.13) y `export OBRA=/carpeta/capN`.

1. `capN.json`: frases, voz y pausa. `voces.py capN $OBRA` graba y guarda los tiempos de cada letra (de ahí salen labios y subtítulos).
2. `capN.py`: planos, cámaras, zooms y gestos. `prueba.py salida.png` retrata a los personajes; `dibujar.py capN muestra 3 7` saca un cuadro de esos planos.
3. `dibujar.py capN fondos` (un fondo por plano, 1 min cada uno) y `dibujar.py capN 0/2` y `1/2` a la vez (personajes, cuadro a cuadro). Si se corta, al repetir sigue donde iba. Un capítulo tarda unas 2 horas con 4 núcleos.
4. `sonidos.py carpeta` (una vez) y `mezcla.py capN carpeta` (con `capN_son.py`). Queda a −14 LUFS.
5. `montar.py capN salida.mp4` con `capN_letreros.json`; con segundos al final saca solo una hoja de muestra.

`frutas.py`: personajes. `escena.py`: luces y decorados (boda, puerta, refri). Voces, música y efectos: ElevenLabs (hechos con IA; decirlo en la descripción).

## Estilo nuevo (desde el 22-12-2026): IA generativa en Buzzy

El usuario pidió este aspecto para las próximas frutinovelas: cabeza de fruta, cuerpo de persona, ropa real y luz de cine. Muestras en `estilo_ia/` (Seedream 5.5, 1k, 9:16, 5 créditos cada una). `fresa.png` sirve de imagen de referencia para que el personaje no cambie.

- Imágenes: Seedream 5.5 (5 créditos) o Nano Banana Pro 2k (28).
- Vídeo: MiniMax-H3 2k, 13 créditos por segundo, hasta 15 s por toma; acepta imágenes y audios de referencia. Un minuto: 780.
- Las voces, la música y la mezcla de este taller se siguen usando.
- El API de imagen y vídeo de ElevenLabs pide plan Pro.

### Capítulo hecho con dibujos de IA animados aquí (sin pagar vídeo)

`estilo_ia/reparto.png` trae a los 6 personajes de frente con la boca cerrada; se recorta en `fresa, platano, pina, mango, coco, manzana.png` (más `novia.png` = `fresa.png` de esa carpeta y `boda.png`).

1. `nitidez.py`: Real-ESRGAN en CPU, dobla el tamaño (unos 2-3 min por dibujo; modelos del paquete de PyPI `realesrgan-ncnn-py`, con `ncnn`).
2. `marioneta.py`: mueve boca, párpados, cejas, cabeza y lágrimas deformando el dibujo. Los puntos de cada cara están en `R`.
3. `cap1b.py` (planos), `cap1b_son.py` (sonido) y `cap1b_letras.py` (letreros). `montar_ia.py cap1b carpeta_dibujos salida.mp4 [segundos]`.

Desde el capítulo 2: `capN.py` empieza con `from base_ia import *` y solo lleva los planos; `capN_letras.py` usa `letras_ia.py`; `velo.png` es el Mango con velo.

Desde el 23-12-2026, por petición del usuario: sin narrador, sin nombres ni títulos en pantalla; solo diálogo, subtítulos de una palabra (`letras_ia.py`) y la música `fondo.mp3` que mandó el usuario (vídeo del grillo con saxofón, para todas las frutinovelas; no se sube aquí porque es de otra persona). Si falta ese archivo, se usa `comedia1` de `sonidos.py`. `cap1c.py` es la boda en este formato.

Dibujos de partida de todas las caras: `estilo_ia/caras/` (se copian a la carpeta de dibujos y se pasan por `nitidez.py`). Los puntos de cada cara están en `R` de `marioneta.py`.

## Portadas
Estilo póster de película (el que pidió el usuario): marco blanco redondeado, personajes que se salen del marco en una escena graciosa, título grande en 3D con textura y una frase pequeña arriba. Se dibujan con IA (9:16, con los personajes como referencia), y luego:
1. `poster.py dibujo.png poster.png`: lo ajusta para que el perfil de TikTok (recorte 3:4) no corte el texto.
2. `con_portada.sh video.mp4 poster.png salida.mp4`: la pone en los 4 primeros cuadros, de donde TikTok coge la portada.

Ejemplos en `estilo_ia/portadas/`. `portada.py` es la versión sencilla sin IA (sin gasto).

## Estilo con movimiento real (desde el capítulo 6)

El usuario pidió «Para q se can asi» con un vídeo de muestra: personajes de cuerpo entero que se mueven, un lugar distinto en cada escena, luz de día y objetos con los que hacen cosas. Personajes nuevos en `estilo_ia/caras_v2/`.

Vídeo: Buzzy, Seedance 2.0 Mini (`dreamina-seedance-2-0-mini-260615`) a 480p, 3 créditos por segundo (unos 180 por minuto), de 4 a 15 s por escena; mueve los labios con el audio que se le pasa. Tarda unos 10-15 min.

1. `capN.json` y `voces.py`, como siempre. El vídeo final tiene que pasar de 60 s (lo pide el usuario): unos 65-70 s sumando las escenas. `capN_escenas.json`: qué frases van en cada escena.
2. `voces_escena.py capN voces escenas`: un audio por escena (`aK.mp3`) y `esc.json`. Se suben los audios y se genera cada escena con las imágenes de los personajes y el audio.
3. Pasar cada escena por `nitidez_video.py` (limpia y duplica el tamaño, unos 2-5 min) y guardarla como `tK.mp4`. `capN.py` es solo `from base_video import *`; el sonido va en `capN_son.py`.
4. El modelo cambia algo el ritmo: transcribir el audio de cada escena, escribir `capN_acople.json` y pasar `acopla.py` (mueve nuestras frases y corta o alarga tramos).
5. Con `OBRA=voces ESC=escenas_acopladas`: `mezcla.py capN sonidos` y `montar_video.py capN salida.mp4`; después `con_portada.sh`. La voz es la nuestra, no la que trae el vídeo.

## Capítulos con escenas ya hechas (sin gastar créditos)

Así se hicieron «La mansión» y «La novia naranja», con Buzzy desconectado: diálogos nuevos sobre tomas de capítulos anteriores.

1. `capN_tomas.json`: qué toma va con cada frase (`f` frase, `t` escena, `de`/`a` segundos; `ze`, `cx`, `cy` encuadre; `noche`, `naranja`, `foto` efectos). La toma necesita al menos la mitad de cuadros que la frase.
2. `OBRA=voces python redobla.py capN escenas salida [segundos…]`: ajusta la boca a la voz nueva. Con segundos hace solo una hoja de muestra; sin ellos, el vídeo.
3. `mezcla.py`, `montar_video.py` y `con_portada.sh`, como siempre. La portada sale de un cuadro con `poster_tomas.py`.
