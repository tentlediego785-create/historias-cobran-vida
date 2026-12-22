# Frutinovela «Pasión Madura»: 3D con Blender (`bpy`), 1080×1920 real, 24 cuadros por segundo

Preparar: `python3 -m venv v && v/bin/pip install bpy pillow numpy` (Python 3.13) y `export OBRA=/carpeta/capN`.

1. `capN.json`: frases, voz y pausa. `voces.py capN $OBRA` graba y guarda los tiempos de cada letra (de ahí salen labios y subtítulos).
2. `capN.py`: planos, cámaras, zooms y gestos. `prueba.py salida.png` retrata a los personajes; `dibujar.py capN muestra 3 7` saca un cuadro de esos planos.
3. `dibujar.py capN fondos` (un fondo por plano, 1 min cada uno) y `dibujar.py capN 0/2` y `1/2` a la vez (personajes, cuadro a cuadro). Si se corta, al repetir sigue donde iba. Un capítulo tarda unas 2 horas con 4 núcleos.
4. `sonidos.py carpeta` (una vez) y `mezcla.py capN carpeta` (con `capN_son.py`). Queda a −14 LUFS.
5. `montar.py capN salida.mp4` con `capN_letreros.json`; con segundos al final saca solo una hoja de muestra.

`frutas.py`: personajes. `escena.py`: luces y decorados (boda, puerta, refri). Voces, música y efectos: ElevenLabs (hechos con IA; decirlo en la descripción).
