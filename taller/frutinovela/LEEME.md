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
